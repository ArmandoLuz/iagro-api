from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from keycloak import KeycloakOpenID, KeycloakAdmin

from src.auth.dependencies import keycloak_openid, keycloak_admin
from src.users.controllers import UserControllers
from src.users.services import UserService


def _build_service(
    kc_openid: KeycloakOpenID = Depends(keycloak_openid),
    kc_admin: KeycloakAdmin = Depends(keycloak_admin),
) -> UserService:
    return UserService(keycloak_openid=kc_openid, keycloak_admin=kc_admin)


def user_dependency(
    service: UserService = Depends(_build_service),
) -> UserControllers:
    return UserControllers(service=service)


def authenticated_user_dependency(
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    service: UserService = Depends(_build_service),
) -> UserControllers:
    return UserControllers(service=service, credentials=credentials)