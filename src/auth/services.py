import json

from fastapi import HTTPException
from keycloak import KeycloakError, KeycloakOpenID

from configs.logger import logger
from src.auth.schemas import TokenRequest, TokenResponse


class AuthService:
    def __init__(self, keycloak_openid: KeycloakOpenID) -> None:
        self.keycloak_openid = keycloak_openid

    async def login(self, credentials: TokenRequest) -> TokenResponse:
        try:
            response = self.keycloak_openid.token(credentials.username, credentials.password)
            return TokenResponse.model_validate(response)

        except KeycloakError as exc:
            logger.error(f"Occurred a error when login user: {exc}")
            detail = json.loads(exc.error_message).get('error')
            raise HTTPException(status_code=exc.response_code, detail=detail)


    async def refresh_token(self, refresh_token: str) -> TokenResponse:
        try:
            response = self.keycloak_openid.refresh_token(refresh_token)
            return TokenResponse.model_validate(response)

        except KeycloakError as exc:
            logger.error(f"Occurred a error when refresh token: {exc}")
            detail = json.loads(exc.error_message).get('error')
            raise HTTPException(status_code=exc.response_code, detail=detail)


    async def logout(self, refresh_token: str) -> None:
        try:
            self.keycloak_openid.logout(refresh_token)

        except KeycloakError as exc:
            logger.error(f"Occurred a error when logout user: {exc}")
            detail = json.loads(exc.error_message).get('error')
            raise HTTPException(status_code=exc.response_code, detail=detail)