import datetime

from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from httpx import AsyncClient, Timeout, _exceptions
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from core.models.dm_magnit import DmMagnit
from core.schemas.dm_magnit import (DmMagnitBase, DmMagnitFilter,
                                    DmMagnitListResponse, DmMagnitResponse)


class DmMagnitRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def select_all(
        self,
        filters: DmMagnitFilter
    ) -> DmMagnitListResponse:
        stmt = select(DmMagnit)

        if filters.date_from:
            stmt = stmt.where(DmMagnit.uploaded_at >= filters.date_from)
        if filters.date_to:
            stmt = stmt.where(DmMagnit.uploaded_at <= filters.date_to)

        if filters.sources:
            stmt = stmt.where(DmMagnit.source_type.in_(filters.sources))

        count_stmt = select(func.count()).select_from(stmt.subquery())
        total = await self.session.scalar(count_stmt)

        stmt = stmt.offset((filters.page - 1) * filters.per_page).limit(filters.per_page)

        items = await self.session.scalars(stmt)
        items = items.all()

        total_pages = (total + filters.per_page - 1) // filters.per_page if total > 0 else 1

        return DmMagnitListResponse(
            items=items,
            total=total,
            page=filters.page,
            per_page=filters.per_page,
            total_pages=total_pages
        )
