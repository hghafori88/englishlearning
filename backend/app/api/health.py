from fastapi import APIRouter
from fastapi.responses import JSONResponse

from backend.app.core.config import get_settings
from backend.app.db.session import check_database_connection

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/live", summary="Process liveness")
async def liveness() -> dict[str, str]:
    settings = get_settings()
    return {"status": "ok", "service": settings.app_name, "version": settings.app_version}


@router.get("/ready", summary="Dependency readiness")
async def readiness() -> JSONResponse:
    try:
        database_ok = await check_database_connection()
    except Exception:
        database_ok = False

    status_code = 200 if database_ok else 503
    status = "ready" if database_ok else "not_ready"
    return JSONResponse(
        status_code=status_code,
        content={
            "status": status,
            "dependencies": {"database": "ok" if database_ok else "unavailable"},
        },
    )
