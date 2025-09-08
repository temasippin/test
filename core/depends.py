from typing import Annotated

from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from sqlalchemy.ext.asyncio import AsyncSession

from core.models import db_helper
from core.repositories.api_key import ApiKeyRepo
from core.repositories.superuser import SuperUserRepo
from core.repositories.dm_magnit import DmMagnitRepo
from core.services.api_key import ApiKeyService
from core.services.dm_magnit import DmMagnitService


# Базовая аутентификация для суперпользователя


security = HTTPBasic()


async def get_superuser_repo(session: AsyncSession = Depends(db_helper.session_getter)):
    return SuperUserRepo(session)


async def authenticate_superuser(
    credentials: HTTPBasicCredentials = Depends(security),
    superuser_repo: SuperUserRepo = Depends(get_superuser_repo)
):
    user = await superuser_repo.get_by_username(credentials.username)
    if not user or not user.is_active or not await superuser_repo.verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid superuser credentials",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user

SuperUserDependency = Annotated[dict, Depends(authenticate_superuser)]


# DmMagnit


async def get_dm_magnit_repo(session: AsyncSession = Depends(db_helper.session_getter)):
    return DmMagnitRepo(session)


async def get_dm_magnit_service(dm_magnit_repo: DmMagnitRepo = Depends(get_dm_magnit_repo)):
    return DmMagnitService(dm_magnit_repo)


DmMagnitRepoDependency = Annotated[DmMagnitRepo, Depends(get_dm_magnit_repo)]
DmMagnitServiceDependency = Annotated[DmMagnitService, Depends(get_dm_magnit_service)]


# API Key dependencies


async def get_api_key_repo(session: AsyncSession = Depends(db_helper.session_getter)):
    return ApiKeyRepo(session)


async def get_api_key_service(api_key_repo: ApiKeyRepo = Depends(get_api_key_repo)):
    return ApiKeyService(api_key_repo)


async def validate_api_key(
    x_api_key: str = Header(
        ...,
        alias="X-API-Key",
        description="API ключ для доступа к защищенным эндпоинтам. Ключ можно получить у администратора системы или сгенерировать через эндпоинт /api/v1/api_key (требует аутентификации суперпользователя). Ключ действителен до 7 дней."
    ),
    api_key_repo: ApiKeyRepo = Depends(get_api_key_repo)
):
    if not await api_key_repo.validate_api_key(x_api_key):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired API key"
        )
    return True


ApiKeyDependency = Annotated[bool, Depends(validate_api_key)]
ApiKeyRepoDependency = Annotated[ApiKeyRepo, Depends(get_api_key_repo)]
ApiKeyServiceDependency = Annotated[ApiKeyService, Depends(get_api_key_service)]
