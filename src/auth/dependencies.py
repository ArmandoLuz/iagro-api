from keycloak import KeycloakOpenID, KeycloakAdmin

from configs.settings import settings
from src.auth.services import AuthService


def keycloak_openid() -> KeycloakOpenID:
    return KeycloakOpenID(
        server_url=settings.KEYCLOAK_URL,
        realm_name=settings.KEYCLOAK_REALM,
        client_id=settings.KEYCLOAK_CLIENT_ID,
        client_secret_key=settings.KEYCLOAK_CLIENT_SECRET,
    )

def keycloak_admin() -> KeycloakAdmin:
    return KeycloakAdmin(
        server_url=settings.KEYCLOAK_URL,
        username=settings.KEYCLOAK_ADMIN,
        password=settings.KEYCLOAK_ADMIN_PASSWORD,
        realm_name=settings.KEYCLOAK_REALM,
        user_realm_name=settings.USER_REALM_NAME,
    )

def auth_dependency() -> AuthService:
    return AuthService(keycloak_openid=keycloak_openid())