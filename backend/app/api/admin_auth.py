from datetime import datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Header, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field

from backend.app.admin.dependencies import get_admin_auth_service
from backend.app.admin.security import (
    AdminAuthConfigurationError,
    AdminAuthService,
    InvalidAdminCredentials,
)

router = APIRouter(prefix="/admin/auth", tags=["admin-auth"])
AdminAuthServiceDep = Annotated[AdminAuthService, Depends(get_admin_auth_service)]


class AdminLoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=1, max_length=256)


class AdminLoginResponse(BaseModel):
    admin_user_id: str
    username: str
    role: str
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime


@router.post("/login", response_model=AdminLoginResponse)
async def admin_login(
    payload: AdminLoginRequest,
    service: AdminAuthServiceDep,
) -> AdminLoginResponse:
    try:
        result = await service.login(payload.username, payload.password)
    except InvalidAdminCredentials as exc:
        raise HTTPException(status_code=401, detail="Invalid username or password.") from exc
    except AdminAuthConfigurationError as exc:
        raise HTTPException(
            status_code=503,
            detail="Admin authentication is not configured.",
        ) from exc

    return AdminLoginResponse(
        admin_user_id=str(result.admin_user_id),
        username=result.username,
        role=result.role,
        access_token=result.access_token,
        expires_at=result.expires_at,
    )


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
async def admin_logout(
    authorization: Annotated[str, Header(alias="Authorization")],
    service: AdminAuthServiceDep,
) -> None:
    scheme, _, token = authorization.partition(" ")
    if scheme.lower() != "bearer" or not token:
        raise HTTPException(status_code=401, detail="Bearer token required.")
    try:
        await service.revoke(token)
    except AdminAuthConfigurationError as exc:
        raise HTTPException(
            status_code=503,
            detail="Admin authentication is not configured.",
        ) from exc
