import uuid

from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from keycloak import KeycloakOpenID, KeycloakAdmin
from sqlalchemy.ext.asyncio import AsyncSession

from database.db import get_async_session
from src.auth.dependencies import keycloak_openid, keycloak_admin
from src.auth.enums import RolesEnum
from src.auth.schemas import AuthContext
from src.property.repositories import PropertyRepository
from src.users.dependencies import authenticated_user_dependency
from src.users.services import UserService


async def get_auth_context(
    credentials: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    session: AsyncSession = Depends(get_async_session),
    keycloak_openid: KeycloakOpenID = Depends(keycloak_openid),
    keycloak_admin: KeycloakAdmin = Depends(keycloak_admin),
    property_repository: PropertyRepository = Depends(PropertyRepository),
) -> AuthContext:
    user_service = UserService(keycloak_openid=keycloak_openid, keycloak_admin=keycloak_admin)
    user_info = await user_service.get_user_info(credentials.credentials)

    property_ids = []
    if RolesEnum.ADMIN not in user_info.roles:
        properties = await property_repository.list_by_user_id(
            user_id=uuid.UUID(user_info.sub), session=session
        )
        property_ids = [property.id for property in properties]

    return AuthContext(user=user_info, property_ids=property_ids)
