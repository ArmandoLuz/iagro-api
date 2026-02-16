from typing import Optional

from fastapi.security import HTTPAuthorizationCredentials
from src.users.schemas import UserCreate, UserDecodedInfo, UserCreateResponse
from src.users.services import UserService


class UserControllers:
    def __init__(self, service: UserService, credentials: Optional[HTTPAuthorizationCredentials] = None):
        self.credentials = credentials
        self.service = service

    async def create_user(self, data: UserCreate) -> UserCreateResponse:
        return await self.service.create_user(data=data)


    async def get_user_info(self) -> UserDecodedInfo:
        return await self.service.get_user_info(self.credentials.credentials)