from uuid import uuid4

import pytest
from cryptography.fernet import Fernet

from backend.app.auth.crypto import (
    EncryptionError,
    PhoneFormatError,
    decrypt_phone,
    encrypt_phone,
    generate_otp_code,
    generate_session_token,
    normalize_e164_phone,
    otp_verifier_digest,
    phone_lookup_digest,
    session_token_digest,
    verify_otp_code,
)


def test_phone_normalization_and_validation() -> None:
    assert normalize_e164_phone("+49 170-1234567") == "+491701234567"
    with pytest.raises(PhoneFormatError):
        normalize_e164_phone("01701234567")


def test_phone_lookup_hash_is_keyed_and_stable() -> None:
    phone = "+491701234567"
    assert phone_lookup_digest(phone, "a" * 32) == phone_lookup_digest(phone, "a" * 32)
    assert phone_lookup_digest(phone, "a" * 32) != phone_lookup_digest(phone, "b" * 32)


def test_phone_encryption_round_trips_and_rejects_tampering() -> None:
    key = Fernet.generate_key().decode("ascii")
    ciphertext = encrypt_phone("+491701234567", key)
    assert decrypt_phone(ciphertext, key) == "+491701234567"
    tampered_char = "A" if ciphertext[10] != "A" else "B"
    tampered = f"{ciphertext[:10]}{tampered_char}{ciphertext[11:]}"
    with pytest.raises(EncryptionError):
        decrypt_phone(tampered, key)


def test_otp_verifier_is_bound_to_phone_and_challenge() -> None:
    phone_hash = "a" * 64
    challenge_id = uuid4()
    code = generate_otp_code()
    pepper = "c" * 32
    digest = otp_verifier_digest(phone_hash, challenge_id, code, pepper)

    assert len(code) == 6
    assert verify_otp_code(phone_hash, challenge_id, code, digest, pepper)
    assert not verify_otp_code("b" * 64, challenge_id, code, digest, pepper)
    assert not verify_otp_code(phone_hash, uuid4(), code, digest, pepper)
    assert not verify_otp_code(phone_hash, challenge_id, "bad", digest, pepper)


def test_session_tokens_are_random_and_only_digests_are_stored() -> None:
    first = generate_session_token()
    second = generate_session_token()
    pepper = "d" * 32

    assert first != second
    assert session_token_digest(first, pepper) != session_token_digest(second, pepper)
    assert len(session_token_digest(first, pepper)) == 64
