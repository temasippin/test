from core.models.mixins.created_at import get_current_dt
import secrets
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, and_

from core.models.api_key import ApiKey
from core.schemas.api_key import ApiKeyCreate


class ApiKeyRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def generate_api_key(self) -> str:
        return secrets.token_urlsafe(32)

    async def create_api_key(self, user_id: int, data: ApiKeyCreate) -> ApiKey:
        key = await self.generate_api_key()
        expires_at = get_current_dt() + timedelta(days=data.expires_days)

        api_key = ApiKey(
            key=key,
            user_id=user_id,
            expires_at=expires_at,
            description=data.description
        )

        self.session.add(api_key)
        await self.session.commit()
        await self.session.refresh(api_key)
        return api_key

    async def validate_api_key(self, api_key: str) -> bool:
        stmt = select(ApiKey).where(
            ApiKey.key == api_key,
            ApiKey.is_active.is_(True),
            ApiKey.expires_at > get_current_dt()
        )
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    async def get_user_api_keys(self, user_id: int):
        stmt = select(ApiKey).where(ApiKey.user_id == user_id).order_by(ApiKey.created_at.desc())
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def revoke_api_key(self, key_id: int, user_id: int) -> bool:
        stmt = update(ApiKey).where(
            and_(ApiKey.id == key_id, ApiKey.user_id == user_id)
        ).values(is_active=False)

        result = await self.session.execute(stmt)
        await self.session.commit()
        return result.rowcount > 0

    async def cleanup_expired_keys(self):
        stmt = update(ApiKey).where(
            ApiKey.expires_at <= get_current_dt()
        ).values(is_active=False)

        await self.session.execute(stmt)
        await self.session.commit()
