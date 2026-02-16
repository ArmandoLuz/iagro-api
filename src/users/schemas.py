import uuid
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
from src.auth.enums import PermissionEnum, RolesEnum


class UserRegisterCredentials(BaseModel):
    value: str = Field(..., min_length=8)
    type: str = Field(default="password")
    temporary: bool = Field(default=False)


class UserCreateAttributes(BaseModel):
    permissions: List[PermissionEnum] = Field(default=[PermissionEnum.READ])


class BaseUserSchema(BaseModel):
    username: str = Field(...)
    email: str = Field(...)
    first_name: str = Field(..., alias="firstName")
    last_name: str = Field(..., alias="lastName")
    enabled: bool = Field(default=True)
    roles: List[RolesEnum] = Field(default=[RolesEnum.PRODUCER])
    attributes: UserCreateAttributes = Field(default_factory=UserCreateAttributes)


class UserCreate(BaseUserSchema):
    credentials: List[UserRegisterCredentials] = Field(...)


class UserCreateResponse(BaseUserSchema):
    sub: str = Field(...)


class UserDecodedInfo(BaseModel):
    sub: str = Field(...)
    email: Optional[str] = Field(default=None)
    preferred_username: str = Field(...)
    name: str = Field(...)
    given_name: str = Field(...)
    family_name: str = Field(...)
    roles: List[str] = Field(default_factory=list)
    permissions: List[str] = Field(default_factory=list)




