import uuid

from fastapi import HTTPException

from src.animal.schemas import AnimalCreateSchema, AnimalResponseSchema
from src.animal.services import AnimalService
from src.auth.enums import RolesEnum, PermissionEnum
from src.auth.schemas import AuthContext
from src.common.controllers import BaseController


class AnimalControllers(BaseController):
    def __init__(self, service: AnimalService, context: AuthContext):
        super().__init__(context)
        self.service = service


    async def create_animal(self, data: AnimalCreateSchema) -> AnimalResponseSchema:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.WRITE)
        can_access_property = self._can_access_property(data.property_id)

        if (is_admin or (is_producer and can_access_property)) and has_permission:
            return await self.service.create(data)

        raise HTTPException(status_code=403, detail="Permission denied")

    async def get_by_id(self, id: uuid.UUID) -> AnimalResponseSchema:
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.get(id=id)

        elif is_producer and has_permission:
            return await self.service.get(id=id, property_ids=self.context.property_ids)

        raise HTTPException(status_code=404, detail="Permission denied")

    async def list_animals(self):
        is_admin = self._has_role(RolesEnum.ADMIN)
        is_producer = self._has_role(RolesEnum.PRODUCER)
        has_permission = self._has_permission(PermissionEnum.READ)

        if is_admin and has_permission:
            return await self.service.list()

        elif is_producer and has_permission:
            return await self.service.list(property_ids=self.context.property_ids)

        raise HTTPException(status_code=404, detail="Permission denied")