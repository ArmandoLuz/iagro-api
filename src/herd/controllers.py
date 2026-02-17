import uuid
from typing import List

from fastapi import HTTPException

from src.auth.enums import PermissionEnum, RolesEnum
from src.auth.schemas import AuthContext
from src.common.controllers import BaseController
from src.herd.schemas import HerdCreateSchema, HerdResponseSchema
from src.herd.services import HerdService


class HerdController(BaseController):
    def __init__(self, service: HerdService, context: AuthContext):
        super().__init__(context)
        self.service = service

    async def create(self, data: HerdCreateSchema) -> HerdResponseSchema:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.WRITE)
        can_access_property = self._can_access_property(data.property_id)

        if is_admin and has_permission:
            return await self.service.create(data=data)

        elif is_producer and has_permission and can_access_property:
            return await self.service.create(data=data)

        raise HTTPException(status_code=403, detail="Permission denied")


    async def get_by_id(self, id: uuid.UUID) -> HerdResponseSchema:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.get(id=id)

        if is_producer and has_permission:
            return await self.service.get(id=id, property_ids=self.context.property_ids)

        raise HTTPException(status_code=403, detail="Permission denied")

    async def list(self) -> List[HerdResponseSchema]:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.list()

        if is_producer and has_permission:
            return await self.service.list(property_ids=self.context.property_ids)

        raise HTTPException(status_code=403, detail="Permission denied")
