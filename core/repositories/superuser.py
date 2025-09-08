from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from core.models.api_key import SuperUser
from utils.security import verify_password


class SuperUserRepo:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_username(self, username: str) -> SuperUser | None:
        stmt = select(SuperUser).where(SuperUser.username == username)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return verify_password(plain_password, hashed_password)

    async def create_superuser(self, username: str, password: str) -> SuperUser:
        from utils.security import get_password_hash

        hashed = get_password_hash(password)
        user = SuperUser(username=username, hashed_password=hashed)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
