from fastapi import HTTPException, status
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from core.repositories.dm_magnit import DmMagnitRepo
from core.schemas.dm_magnit import (DmMagnitBase, DmMagnitListResponse,
                                    DmMagnitResponse)


class DmMagnitService:
    def __init__(self, dm_magnit_repo: DmMagnitRepo):
        self.dm_magnit_repo = dm_magnit_repo

    async def select_all(
        self,
        session: AsyncSession
    ) -> DmMagnitListResponse:
        return await self.dm_magnit_repo.select_all(session=session)
