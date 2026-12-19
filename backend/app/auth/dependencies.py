from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.auth.providers import OtpDeliveryProvider
from backend.app.auth.service import AuthService, OtpDeliveryUnavailable
from backend.app.core.config import Settings, get_settings
from backend.app.db.session import get_db_session


class UnconfiguredOtpDeliveryProvider:
    async def send_code(self, *, phone_number: str, code: str) -> None:
        del phone_number, code
        raise OtpDeliveryUnavailable("Configure a real SMS provider before enabling OTP delivery.")


def get_otp_delivery_provider() -> OtpDeliveryProvider:
    # Fail closed. A real provider must replace this dependency in deployment configuration.
    return UnconfiguredOtpDeliveryProvider()


async def get_auth_service(
    session: Annotated[AsyncSession, Depends(get_db_session)],
    settings: Annotated[Settings, Depends(get_settings)],
    delivery_provider: Annotated[OtpDeliveryProvider, Depends(get_otp_delivery_provider)],
) -> AsyncIterator[AuthService]:
    yield AuthService(
        session=session,
        settings=settings,
        delivery_provider=delivery_provider,
    )
