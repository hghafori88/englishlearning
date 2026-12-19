import hashlib
import hmac
import re
import secrets
from uuid import UUID

from cryptography.fernet import Fernet, InvalidToken

_PHONE_PATTERN = re.compile(r"^\+[1-9][0-9]{7,14}$")
_OTP_DIGITS = 6


class PhoneFormatError(ValueError):
    """Raised when a phone number is not in E.164 format."""


class EncryptionError(ValueError):
    """Raised when phone ciphertext cannot be authenticated or decrypted."""


def normalize_e164_phone(phone: str) -> str:
    normalized = (
        phone.strip()
        .replace(" ", "")
        .replace("-", "")
        .replace("(", "")
        .replace(")", "")
    )
    if not _PHONE_PATTERN.fullmatch(normalized):
        raise PhoneFormatError("Phone number must be provided in E.164 format.")
    return normalized


def phone_lookup_digest(phone: str, secret: str) -> str:
    if len(secret) < 32:
        raise ValueError("Phone lookup HMAC secret must contain at least 32 characters.")
    normalized = normalize_e164_phone(phone)
    return hmac.new(secret.encode(), normalized.encode("utf-8"), hashlib.sha256).hexdigest()


def encrypt_phone(phone: str, encryption_key: str) -> str:
    normalized = normalize_e164_phone(phone)
    try:
        encrypted = Fernet(encryption_key.encode("ascii")).encrypt(normalized.encode())
        return encrypted.decode("ascii")
    except (ValueError, UnicodeEncodeError) as exc:
        raise ValueError("PHONE_ENCRYPTION_KEY must be a valid Fernet key.") from exc


def decrypt_phone(ciphertext: str, encryption_key: str) -> str:
    try:
        raw = Fernet(encryption_key.encode("ascii")).decrypt(ciphertext.encode("ascii"))
        return normalize_e164_phone(raw.decode("utf-8"))
    except (InvalidToken, ValueError, UnicodeEncodeError) as exc:
        raise EncryptionError("Phone ciphertext authentication or decryption failed.") from exc


def generate_otp_code() -> str:
    return f"{secrets.randbelow(10**_OTP_DIGITS):0{_OTP_DIGITS}d}"


def otp_verifier_digest(
    phone_lookup_hash: str,
    challenge_id: UUID,
    code: str,
    pepper: str,
) -> str:
    if len(pepper) < 32:
        raise ValueError("OTP hash pepper must contain at least 32 characters.")
    if not re.fullmatch(r"[0-9]{6}", code):
        raise ValueError("OTP code must contain exactly six digits.")
    message = f"{phone_lookup_hash}:{challenge_id}:{code}".encode("utf-8")
    return hmac.new(pepper.encode("utf-8"), message, hashlib.sha256).hexdigest()


def verify_otp_code(
    phone_lookup_hash: str,
    challenge_id: UUID,
    supplied_code: str,
    stored_verifier: str,
    pepper: str,
) -> bool:
    try:
        candidate = otp_verifier_digest(phone_lookup_hash, challenge_id, supplied_code, pepper)
    except ValueError:
        return False
    return hmac.compare_digest(candidate, stored_verifier)


def generate_session_token() -> str:
    return secrets.token_urlsafe(32)


def session_token_digest(token: str, pepper: str) -> str:
    if len(pepper) < 32:
        raise ValueError("Session hash pepper must contain at least 32 characters.")
    return hmac.new(pepper.encode("utf-8"), token.encode("utf-8"), hashlib.sha256).hexdigest()
