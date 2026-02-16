from src.auth.services import AuthService
from src.auth.schemas import TokenRequest, TokenResponse


class AuthController:
    def __init__(self, service: AuthService):
        self.service = service

    async def login(self, credentials: TokenRequest) -> TokenResponse:
        return await self.service.login(credentials=credentials)

    async def refresh_token(self, refresh_token: str) -> TokenResponse:
        return await self.service.refresh_token(refresh_token=refresh_token)

    async def logout(self, refresh_token: str) -> None:
        return await self.service.logout(refresh_token=refresh_token)