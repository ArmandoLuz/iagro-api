import json

from fastapi import HTTPException
from keycloak import KeycloakAdmin, KeycloakError, KeycloakOpenID

from configs.logger import logger
from src.users.schemas import UserCreate, UserCreateResponse, UserDecodedInfo


class UserService:
    def __init__(self, keycloak_openid: KeycloakOpenID, keycloak_admin: KeycloakAdmin):
        self.keycloak_openid = keycloak_openid
        self.keycloak_admin = keycloak_admin

    async def create_user(self, data: UserCreate) -> UserCreateResponse:
        try:
            payload = data.model_dump(by_alias=True)
            roles = [role.value for role in payload.pop("roles", [])]

            user_id = self.keycloak_admin.create_user(payload=payload, exist_ok=True)

            roles = [self.keycloak_admin.get_realm_role(role) for role in roles]
            self.keycloak_admin.assign_realm_roles(user_id=user_id, roles=roles)

            return UserCreateResponse(**data.model_dump(by_alias=True), sub=user_id)

        except KeycloakError as exc:
            logger.error(f"Occurred a error when create user: {json.loads(exc.response_body)}")
            detail = json.loads(exc.response_body).get('error')
            raise HTTPException(status_code=exc.response_code, detail=detail)


    async def get_user_info(self, access_token: str) -> UserDecodedInfo:
        try:
            token_data = self.keycloak_openid.decode_token(access_token)
            token_data['roles'] = token_data.get("realm_access", {}).get("roles", [])
            return UserDecodedInfo.model_validate(token_data)

        except KeycloakError as exc:
            logger.error(f"Occurred a error when get user info: {exc}")
            detail = json.loads(exc.response_body).get('error')
            raise HTTPException(status_code=exc.response_code, detail=detail)

