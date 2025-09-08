from datetime import datetime

from pydantic import BaseModel, Field


class ApiKeyCreate(BaseModel):
    description: str = Field(None, max_length=255)
    expires_days: int = Field(ge=1, le=7, default=7)


class ApiKeyResponse(BaseModel):
    id: int
    key: str
    created_at: datetime
    expires_at: datetime
    description: str | None
    is_active: bool

    class Config:
        from_attributes = True


class ApiKeyListResponse(BaseModel):
    items: list[ApiKeyResponse]
