from datetime import datetime
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel, ConfigDict, field_validator

from backend.app.auth.crypto import PhoneFormatError, normalize_e164_phone
from backend.app.auth.dependencies import get_auth_service
from backend.app.auth.service import (
    AuthConfigurationError,
    AuthService,
    InvalidOtp,
    OtpDeliveryUnavailable,
    OtpRateLimitExceeded,
    ParentAccountDisabled,
)

router = APIRouter(prefix="/auth", tags=["authentication"])
AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]


class OtpRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    phone_number: str

    @field_validator("phone_number")
    @classmethod
    def validate_phone_number(cls, value: str) -> str:
        try:
            return normalize_e164_phone(value)
        except PhoneFormatError as exc:
            raise ValueError(str(exc)) from exc


class OtpVerifyRequest(OtpRequest):
    challenge_id: UUID
    code: str

    @field_validator("code")
    @classmethod
    def validate_code(cls, value: str) -> str:
        if len(value) != 6 or not value.isascii() or not value.isdigit():
            raise ValueError("OTP code must contain exactly six digits.")
        return value


class OtpRequestResponse(BaseModel):
    challenge_id: UUID
    expires_at: datetime
    resend_after_seconds: int


class AuthSessionResponse(BaseModel):
    parent_id: UUID
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime


@router.post(
    "/otp/request",
    response_model=OtpRequestResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def request_otp(
    payload: OtpRequest,
    service: AuthServiceDep,
) -> OtpRequestResponse:
    try:
        result = await service.request_otp(payload.phone_number)
    except OtpRateLimitExceeded as exc:
        raise HTTPException(status_code=429, detail="Too many OTP requests.") from exc
    except (AuthConfigurationError, OtpDeliveryUnavailable) as exc:
        raise HTTPException(
            status_code=503,
            detail="OTP delivery is not configured or is temporarily unavailable.",
        ) from exc

    return OtpRequestResponse(
        challenge_id=result.challenge_id,
        expires_at=result.expires_at,
        resend_after_seconds=result.resend_after_seconds,
    )


@router.post("/otp/verify", response_model=AuthSessionResponse)
async def verify_otp(
    payload: OtpVerifyRequest,
    service: AuthServiceDep,
) -> AuthSessionResponse:
    try:
        result = await service.verify_otp(
            payload.phone_number,
            payload.challenge_id,
            payload.code,
        )
    except InvalidOtp as exc:
        raise HTTPException(status_code=401, detail="The OTP is invalid or has expired.") from exc
    except ParentAccountDisabled as exc:
        raise HTTPException(status_code=403, detail="This parent account is disabled.") from exc
    except AuthConfigurationError as exc:
        raise HTTPException(status_code=503, detail="Authentication is not configured.") from exc

    return AuthSessionResponse(
        parent_id=result.parent_id,
        access_token=result.access_token,
        expires_at=result.expires_at,
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def logout(
    authorization: Annotated[str, Header(alias="Authorization")],
    service: AuthServiceDep,
) -> None:
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=401, detail="Bearer token required.")
    try:
        await service.revoke_session(token)
    except AuthConfigurationError as exc:
        raise HTTPException(
            status_code=503,
            detail="Authentication is not configured.",
        ) from exc
