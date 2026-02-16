import uuid
from typing import List

from pydantic import BaseModel, Field

from src.users.schemas import UserDecodedInfo


class TokenRequest(BaseModel):
    username: str = Field(...)
    password: str = Field(...)


class TokenResponse(BaseModel):
    access_token: str = Field(...)
    refresh_token: str = Field(...)
    token_type: str = Field(default="Bearer")
    expires_in: int = Field(...)


class AuthContext(BaseModel):
    user: UserDecodedInfo
    property_ids: List[uuid.UUID] = Field(default_factory=list)
