import uuid
from typing import List

from fastapi import APIRouter, Depends
from starlette import status

from src.property.controllers import PropertyController
from src.property.dependencies import property_dependency
from src.property.schemas import PropertyCreateSchema, PropertyResponseSchema

router = APIRouter(
    prefix="/properties",
    tags=["Properties"],
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=PropertyResponseSchema,
    summary="Create a property",
)
async def create_property(
    data: PropertyCreateSchema,
    controller: PropertyController = Depends(property_dependency),
) -> PropertyResponseSchema:
    return await controller.create(data=data)


@router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=List[PropertyResponseSchema],
    summary="List properties",
)
async def list_properties(
    controller: PropertyController = Depends(property_dependency),
) -> List[PropertyResponseSchema]:
    return await controller.list()


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=PropertyResponseSchema,
    summary="Get property by id",
)
async def get_property(
    id: uuid.UUID,
    controller: PropertyController = Depends(property_dependency),
) -> PropertyResponseSchema:
    return await controller.get_by_user_id(id=id)
