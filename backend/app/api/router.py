from fastapi import APIRouter

from backend.app.api.admin_auth import router as admin_auth_router
from backend.app.api.admin_curriculum import router as admin_curriculum_router

from backend.app.api.auth import router as auth_router
from backend.app.api.children import router as children_router
from backend.app.api.health import router as health_router
from backend.app.api.learning import router as learning_router
from backend.app.api.tutor import router as tutor_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(health_router)
api_router.include_router(auth_router)
api_router.include_router(children_router)
api_router.include_router(learning_router)
api_router.include_router(tutor_router)
api_router.include_router(admin_auth_router)
api_router.include_router(admin_curriculum_router)
