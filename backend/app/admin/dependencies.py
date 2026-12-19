from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.security import (
    AdminAuthConfigurationError,
    AdminAuthService,
    AdminPrincipal,
)
from backend.app.core.config import Settings, get_settings
from backend.app.db.session import get_db_session

admin_bearer_scheme = HTTPBearer()


async def get_admin_auth_service(
    session: Annotated[AsyncSession, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> AsyncIterator[AdminAuthService]:
    yield AdminAuthService(session=session, settings=settings)


async def get_current_admin(
    credentials: Annotated[
        HTTPAuthorizationCredentials,
        Depends(admin_bearer_scheme),
    ],
    service: Annotated[AdminAuthService, Depends(get_admin_auth_service)],
) -> AdminPrincipal:
    try:
        principal = await service.authenticate(credentials.credentials)
    except AdminAuthConfigurationError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Admin authentication is not configured.",
        ) from exc

    if principal is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="A valid admin session is required.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return principal


async def require_content_admin(
    principal: Annotated[AdminPrincipal, Depends(get_current_admin)],
) -> AdminPrincipal:
    if principal.role not in {"content_admin", "super_admin"}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role.")
    return principal
