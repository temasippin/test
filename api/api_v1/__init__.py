from fastapi import APIRouter

from core.config import settings

from .api_key import router as api_key_router
from .dm import router as dm_router

router = APIRouter(
    prefix=settings.api.v1.prefix,
)

router.include_router(dm_router)

router.include_router(api_key_router, prefix=settings.api.v1.api_key_prefix)
