import logging
from datetime import date
from typing import Annotated, List, Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from core.depends import ApiKeyDependency, DmMagnitServiceDependency
from core.models import db_helper
from core.schemas.dm_magnit import DmMagnitFilter, DmMagnitListResponse

router = APIRouter()


@router.get("", response_model=DmMagnitListResponse)
async def get_all_rows(
    dm_magnit_service: DmMagnitServiceDependency,
    api_key_valid: ApiKeyDependency,
    date_from: Optional[date] = Query(None, description="Фильтр от даты (включительно)"),
    date_to: Optional[date] = Query(None, description="Фильтр до даты (включительно)"),
    sources: Optional[List[str]] = Query(None, description="Список источников для фильтрации"),
    page: int = Query(1, ge=1, description="Номер страницы"),
    per_page: int = Query(1000, ge=1, le=1000, description="Количество записей на странице (макс. 1000)"),
):
    filters = DmMagnitFilter(
        date_from=date_from,
        date_to=date_to,
        sources=sources,
        page=page,
        per_page=per_page
    )

    return await dm_magnit_service.select_all(filters=filters)
