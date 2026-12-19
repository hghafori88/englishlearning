from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

from cryptography.fernet import Fernet
from sqlalchemy import func, select, text
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.auth.crypto import (
    encrypt_phone,
    generate_otp_code,
    generate_session_token,
    normalize_e164_phone,
    otp_verifier_digest,
    phone_lookup_digest,
    session_token_digest,
    verify_otp_code,
)
from backend.app.auth.providers import OtpDeliveryProvider
from backend.app.core.config import Settings
from backend.app.models import OtpChallenge, Parent, ParentSession


class AuthConfigurationError(RuntimeError):
    """Raised when required authentication secrets are missing or invalid."""


class OtpDeliveryUnavailable(RuntimeError):
    """Raised when no real OTP delivery provider is configured."""


class OtpRateLimitExceeded(RuntimeError):
    """Raised when too many OTP requests are made for one phone number."""


class InvalidOtp(RuntimeError):
    """Raised for missing, expired, consumed, or invalid OTP challenges."""


class ParentAccountDisabled(RuntimeError):
    """Raised when a parent account is disabled."""


@dataclass(frozen=True)
class OtpRequestResult:
    challenge_id: UUID
    expires_at: datetime
    resend_after_seconds: int


@dataclass(frozen=True)
class AuthSessionResult:
    parent_id: UUID
    access_token: str
    expires_at: datetime


class AuthService:
    OTP_TTL = timedelta(minutes=5)
    OTP_RATE_WINDOW = timedelta(minutes=10)
    OTP_MAX_REQUESTS = 3
    OTP_MAX_ATTEMPTS = 5
    SESSION_TTL = timedelta(days=30)

    def __init__(
        self,
        *,
        session: AsyncSession,
        settings: Settings,
        delivery_provider: OtpDeliveryProvider,
    ) -> None:
        self.session = session
        self.settings = settings
        self.delivery_provider = delivery_provider

    def _required_secret(self, attribute: str) -> str:
        value = getattr(self.settings, attribute, None)
        if not value:
            raise AuthConfigurationError(
                f"Authentication setting {attribute} is not configured."
            )
        if attribute == "phone_encryption_key":
            try:
                Fernet(value.encode("ascii"))
            except (ValueError, UnicodeEncodeError) as exc:
                raise AuthConfigurationError(
                    "PHONE_ENCRYPTION_KEY must be a valid Fernet key."
                ) from exc
        elif len(value) < 32:
            raise AuthConfigurationError(f"Authentication setting {attribute} is too short.")
        return value

    def _phone_hash(self, phone_number: str) -> tuple[str, str]:
        normalized = normalize_e164_phone(phone_number)
        secret = self._required_secret("phone_lookup_hmac_key")
        return normalized, phone_lookup_digest(normalized, secret)

    async def request_otp(self, phone_number: str) -> OtpRequestResult:
        normalized, phone_hash = self._phone_hash(phone_number)
        pepper = self._required_secret("otp_hash_pepper")
        now = datetime.now(UTC)

        # Serialize requests for the same phone on PostgreSQL so concurrent callers
        # cannot all pass the request-count check at the same time.
        if self.session.get_bind().dialect.name == "postgresql":
            lock_key = int(phone_hash[:15], 16)
            await self.session.execute(
                text("SELECT pg_advisory_xact_lock(:lock_key)"),
                {"lock_key": lock_key},
            )

        recent_count = await self.session.scalar(
            select(func.count())
            .select_from(OtpChallenge)
            .where(
                OtpChallenge.phone_lookup_hash == phone_hash,
                OtpChallenge.created_at >= now - self.OTP_RATE_WINDOW,
            )
        )
        if (recent_count or 0) >= self.OTP_MAX_REQUESTS:
            await self.session.rollback()
            raise OtpRateLimitExceeded("Too many OTP requests. Try again later.")

        challenge_id = uuid4()
        code = generate_otp_code()
        expires_at = now + self.OTP_TTL
        challenge = OtpChallenge(
            id=challenge_id,
            phone_lookup_hash=phone_hash,
            code_verifier_hash=otp_verifier_digest(
                phone_hash,
                challenge_id,
                code,
                pepper,
            ),
            expires_at=expires_at,
        )
        self.session.add(challenge)
        await self.session.commit()

        try:
            await self.delivery_provider.send_code(phone_number=normalized, code=code)
        except Exception as exc:
            challenge.consumed_at = datetime.now(UTC)
            await self.session.commit()
            raise OtpDeliveryUnavailable(
                "OTP delivery is unavailable. No code was confirmed as delivered."
            ) from exc

        return OtpRequestResult(
            challenge_id=challenge_id,
            expires_at=expires_at,
            resend_after_seconds=60,
        )

    async def verify_otp(
        self,
        phone_number: str,
        challenge_id: UUID,
        code: str,
    ) -> AuthSessionResult:
        normalized, phone_hash = self._phone_hash(phone_number)
        otp_pepper = self._required_secret("otp_hash_pepper")
        session_pepper = self._required_secret("session_hash_pepper")
        encryption_key = self._required_secret("phone_encryption_key")
        now = datetime.now(UTC)

        result = await self.session.execute(
            select(OtpChallenge)
            .where(
                OtpChallenge.id == challenge_id,
                OtpChallenge.phone_lookup_hash == phone_hash,
            )
            .with_for_update()
        )
        challenge = result.scalar_one_or_none()
        if challenge is None or challenge.consumed_at is not None:
            raise InvalidOtp("The OTP is invalid or has expired.")

        expiry = challenge.expires_at
        if expiry.tzinfo is None:
            expiry = expiry.replace(tzinfo=UTC)
        if expiry <= now or challenge.failed_attempts >= self.OTP_MAX_ATTEMPTS:
            challenge.consumed_at = now
            await self.session.commit()
            raise InvalidOtp("The OTP is invalid or has expired.")

        valid = verify_otp_code(
            phone_hash,
            challenge_id,
            code,
            challenge.code_verifier_hash,
            otp_pepper,
        )
        if not valid:
            challenge.failed_attempts += 1
            if challenge.failed_attempts >= self.OTP_MAX_ATTEMPTS:
                challenge.consumed_at = now
            await self.session.commit()
            raise InvalidOtp("The OTP is invalid or has expired.")

        challenge.consumed_at = now
        parent_result = await self.session.execute(
            select(Parent)
            .where(Parent.phone_lookup_hash == phone_hash)
            .with_for_update()
        )
        parent = parent_result.scalar_one_or_none()
        if parent is None:
            parent = Parent(
                phone_lookup_hash=phone_hash,
                phone_ciphertext=encrypt_phone(normalized, encryption_key),
            )
            self.session.add(parent)
            await self.session.flush()
        elif not parent.is_active:
            await self.session.commit()
            raise ParentAccountDisabled("This parent account is disabled.")

        access_token = generate_session_token()
        expires_at = now + self.SESSION_TTL
        session_record = ParentSession(
            parent_id=parent.id,
            token_lookup_hash=session_token_digest(access_token, session_pepper),
            expires_at=expires_at,
        )
        self.session.add(session_record)
        await self.session.commit()

        return AuthSessionResult(
            parent_id=parent.id,
            access_token=access_token,
            expires_at=expires_at,
        )

    async def authenticate_session(self, access_token: str) -> UUID | None:
        pepper = self._required_secret("session_hash_pepper")
        digest = session_token_digest(access_token, pepper)
        now = datetime.now(UTC)
        result = await self.session.execute(
            select(ParentSession, Parent)
            .join(Parent, Parent.id == ParentSession.parent_id)
            .where(
                ParentSession.token_lookup_hash == digest,
                ParentSession.revoked_at.is_(None),
                ParentSession.expires_at > now,
                Parent.is_active.is_(True),
            )
        )
        row = result.one_or_none()
        if row is None:
            return None
        session_record, parent = row
        session_record.last_seen_at = now
        await self.session.commit()
        return parent.id

    async def revoke_session(self, access_token: str) -> bool:
        pepper = self._required_secret("session_hash_pepper")
        digest = session_token_digest(access_token, pepper)
        result = await self.session.execute(
            select(ParentSession).where(
                ParentSession.token_lookup_hash == digest,
                ParentSession.revoked_at.is_(None),
            )
        )
        session_record = result.scalar_one_or_none()
        if session_record is None:
            return False
        session_record.revoked_at = datetime.now(UTC)
        await self.session.commit()
        return True
