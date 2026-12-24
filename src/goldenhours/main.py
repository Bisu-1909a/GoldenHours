from fastapi import FastAPI

from goldenhours.config import get_settings
from goldenhours.routers.health import router as health_router

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Emergency pre-arrival coordination and hospital-readiness prototype.",
    version="0.1.0",
    debug=settings.debug and settings.environment != "production",
)

app.include_router(health_router)
