import uuid
from typing import List

from keycloak.authorization import permission

from src.auth.enums import RolesEnum, PermissionEnum
from src.auth.schemas import AuthContext


class BaseController:
    def __init__(self, context: AuthContext):
        self.context = context

    def _has_role(self, role: RolesEnum) -> bool:
        return role in self.context.user.roles

    def _has_any_required_roles(self, roles: List[RolesEnum]) -> bool:
        return any(role in self.context.user.roles for role in roles)

    def _has_required_roles(self, roles: RolesEnum) -> bool:
        return all(role in self.context.user.roles for role in roles)


    def _has_permission(self, permission: PermissionEnum) -> bool:
        return permission.value in self.context.user.permissions

    def _has_any_required_permission(self, permissions: PermissionEnum) -> bool:
        return any(permission in self.context.user.permissions for permission in permissions)

    def _has_required_permissions(self, permissions: PermissionEnum) -> bool:
        return all(permission in self.context.user.permissions for permission in permissions)

    def _can_access_property(self, property_id: uuid.UUID) -> bool:
        return property_id in self.context.property_ids

