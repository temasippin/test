from core.repositories.api_key import ApiKeyRepo
from core.schemas.api_key import ApiKeyCreate, ApiKeyResponse


class ApiKeyService:
    def __init__(self, api_key_repo: ApiKeyRepo):
        self.api_key_repo = api_key_repo

    async def create_api_key(self, user_id: int, data: ApiKeyCreate) -> ApiKeyResponse:
        api_key = await self.api_key_repo.create_api_key(user_id, data)
        return ApiKeyResponse.model_validate(api_key)

    async def get_user_api_keys(self, user_id: int):
        keys = await self.api_key_repo.get_user_api_keys(user_id)
        return [ApiKeyResponse.model_validate(key) for key in keys]

    async def revoke_api_key(self, user_id: int, key_id: int) -> bool:
        return await self.api_key_repo.revoke_api_key(key_id, user_id)
