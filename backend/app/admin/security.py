import hmac
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from uuid import UUID

from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerificationError, VerifyMismatchError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.auth.crypto import generate_session_token
from backend.app.core.config import Settings
from backend.app.models import AdminSession, AdminUser


_PASSWORD_HASHER = PasswordHasher(time_cost=3, memory_cost=65536, parallelism=2)
_DUMMY_PASSWORD_HASH = _PASSWORD_HASHER.hash("not-a-valid-admin-credential")


class AdminAuthConfigurationError(RuntimeError):
    """Raised when admin authentication is not fully configured."""


class InvalidAdminCredentials(RuntimeError):
    """Raised for invalid username/password pairs."""


@dataclass(frozen=True)
class AdminSessionResult:
    admin_user_id: UUID
    username: str
    role: str
    access_token: str
    expires_at: datetime


@dataclass(frozen=True)
class AdminPrincipal:
    admin_user_id: UUID
    username: str
    role: str


def hash_admin_password(password: str) -> str:
    if len(password) < 14:
        raise ValueError("Admin password must contain at least 14 characters.")
    if len(password) > 256:
        raise ValueError("Admin password is too long.")
    return _PASSWORD_HASHER.hash(password)


def _verify_password(encoded_hash: str, password: str) -> bool:
    try:
        return _PASSWORD_HASHER.verify(encoded_hash, password)
    except (VerifyMismatchError, VerificationError, InvalidHashError):
        return False


class AdminAuthService:
    SESSION_TTL = timedelta(hours=8)

    def __init__(self, *, session: AsyncSession, settings: Settings) -> None:
        self.session = session
        self.settings = settings

    def _pepper(self) -> str:
        value = self.settings.admin_session_hash_pepper
        if not value or len(value) < 32:
            raise AdminAuthConfigurationError(
                "ADMIN_SESSION_HASH_PEPPER must contain at least 32 characters."
            )
        return value

    def _token_digest(self, token: str) -> str:
        import hashlib

        return hmac.new(
            self._pepper().encode(),
            token.encode(),
            hashlib.sha256,
        ).hexdigest()

    async def login(self, username: str, password: str) -> AdminSessionResult:
        normalized_username = username.strip().lower()
        result = await self.session.execute(
            select(AdminUser).where(AdminUser.username == normalized_username)
        )
        user = result.scalar_one_or_none()

        if user is None:
            _verify_password(_DUMMY_PASSWORD_HASH, password)
            raise InvalidAdminCredentials("Invalid username or password.")

        if not _verify_password(user.password_hash, password) or not user.is_active:
            raise InvalidAdminCredentials("Invalid username or password.")

        token = generate_session_token()
        now = datetime.now(UTC)
        expires_at = now + self.SESSION_TTL
        user.last_login_at = now
        self.session.add(
            AdminSession(
                admin_user_id=user.id,
                token_lookup_hash=self._token_digest(token),
                expires_at=expires_at,
            )
        )
        await self.session.commit()

        return AdminSessionResult(
            admin_user_id=user.id,
            username=user.username,
            role=user.role,
            access_token=token,
            expires_at=expires_at,
        )

    async def authenticate(self, token: str) -> AdminPrincipal | None:
        digest = self._token_digest(token)
        now = datetime.now(UTC)
        result = await self.session.execute(
            select(AdminSession, AdminUser)
            .join(AdminUser, AdminUser.id == AdminSession.admin_user_id)
            .where(
                AdminSession.token_lookup_hash == digest,
                AdminSession.revoked_at.is_(None),
                AdminSession.expires_at > now,
                AdminUser.is_active.is_(True),
            )
        )
        row = result.one_or_none()
        if row is None:
            return None

        session_record, user = row
        session_record.last_seen_at = now
        await self.session.commit()
        return AdminPrincipal(
            admin_user_id=user.id,
            username=user.username,
            role=user.role,
        )

    async def revoke(self, token: str) -> bool:
        digest = self._token_digest(token)
        result = await self.session.execute(
            select(AdminSession).where(
                AdminSession.token_lookup_hash == digest,
                AdminSession.revoked_at.is_(None),
            )
        )
        session_record = result.scalar_one_or_none()
        if session_record is None:
            return False
        session_record.revoked_at = datetime.now(UTC)
        await self.session.commit()
        return True
