from typing import Protocol


class OtpDeliveryProvider(Protocol):
    """External OTP delivery contract. Implementations must not log verification codes."""

    async def send_code(self, *, phone_number: str, code: str) -> None:
        """Deliver a short-lived code through the configured provider."""
        ...
