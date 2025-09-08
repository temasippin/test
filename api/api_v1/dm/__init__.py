from fastapi import APIRouter

from core.config import settings

from .dm_magnit import router as magnit_router

router = APIRouter(
    prefix=settings.api.v1.dm_prefix,
    tags=["DM"]
)

router.include_router(
    magnit_router,
    prefix=settings.api.v1.magnit_prefix,
)
