import uuid
from typing import List

from fastapi import HTTPException

from src.auth.enums import PermissionEnum, RolesEnum
from src.auth.schemas import AuthContext
from src.common.controllers import BaseController
from src.property.schemas import PropertyCreateSchema, PropertyResponseSchema
from src.property.services import PropertyService


class PropertyController(BaseController):
    def __init__(self, service: PropertyService, context: AuthContext):
        super().__init__(context)
        self.service = service

    async def create(self, data: PropertyCreateSchema) -> PropertyResponseSchema:
        has_role = self._has_any_required_roles([RolesEnum.ADMIN, RolesEnum.PRODUCER])
        has_permission = self._has_permission(PermissionEnum.WRITE)

        if has_role and has_permission:
            return await self.service.create(data=data)

        raise HTTPException(status_code=403, detail="Permission denied")

    async def get_by_user_id(self, id: uuid.UUID) -> PropertyResponseSchema:
        is_producer = self._has_role(RolesEnum.PRODUCER)
        is_admin = self._has_role(RolesEnum.ADMIN)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.get(id=id)

        elif is_producer and has_permission:
            return await self.service.get_by_user_id(id=id, user_id=uuid.UUID(self.context.user.sub))

        raise HTTPException(status_code=403, detail="Permission denied")

    async def list(self) -> List[PropertyResponseSchema]:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.list_all()

        if is_producer and has_permission:
            return await self.service.list(user_id=uuid.UUID(self.context.user.sub))

        raise HTTPException(status_code=403, detail="Permission denied")
