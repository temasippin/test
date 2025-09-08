from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from core.depends import SuperUserDependency, ApiKeyServiceDependency, ApiKeyRepoDependency
from core.schemas.api_key import ApiKeyCreate, ApiKeyResponse, ApiKeyListResponse
from core.models import db_helper


router = APIRouter(tags=['API'])


@router.post("", response_model=ApiKeyResponse)
async def create_api_key(
    data: ApiKeyCreate,
    api_key_service: ApiKeyServiceDependency,
    superuser: SuperUserDependency,
):
    try:
        return await api_key_service.create_api_key(superuser.id, data)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("", response_model=ApiKeyListResponse)
async def list_api_keys(
    api_key_service: ApiKeyServiceDependency,
    superuser: SuperUserDependency,
):
    keys = await api_key_service.get_user_api_keys(superuser.id)
    return ApiKeyListResponse(items=keys)


@router.delete("/{key_id}")
async def revoke_api_key(
    key_id: int,
    api_key_service: ApiKeyServiceDependency,
    superuser: SuperUserDependency,
):
    success = await api_key_service.revoke_api_key(superuser.id, key_id)

    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="API key not found")

    return {"message": "API key revoked successfully"}
