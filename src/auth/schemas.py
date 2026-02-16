from pydantic import BaseModel, Field


class TokenRequest(BaseModel):
    username: str = Field(...)
    password: str = Field(...)


class TokenResponse(BaseModel):
    access_token: str = Field(...)
    refresh_token: str = Field(...)
    token_type: str = Field(default="Bearer")
    expires_in: int = Field(...)
