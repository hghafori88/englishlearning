import httpx
import pytest

from backend.app.main import app


@pytest.mark.asyncio
async def test_otp_request_fails_closed_without_authentication_secrets() -> None:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/auth/otp/request",
            json={"phone_number": "+491701234567"},
        )

    assert response.status_code == 503
    assert "not configured" in response.json()["detail"]


@pytest.mark.asyncio
async def test_otp_request_rejects_non_e164_phone_number() -> None:
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app),
        base_url="http://test",
    ) as client:
        response = await client.post(
            "/api/v1/auth/otp/request",
            json={"phone_number": "01701234567"},
        )

    assert response.status_code == 422
