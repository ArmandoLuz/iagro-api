import uuid
from typing import List

from fastapi import APIRouter, Depends
from starlette import status

from src.herd.controllers import HerdController
from src.herd.dependencies import herd_dependency
from src.herd.schemas import HerdCreateSchema, HerdResponseSchema

router = APIRouter(
    prefix="/herds",
    tags=["Herds"],
)


@router.post(
    "",
    status_code=status.HTTP_201_CREATED,
    response_model=HerdResponseSchema,
    summary="Create a herd",
)
async def create_herd(
    data: HerdCreateSchema,
    controller: HerdController = Depends(herd_dependency),
) -> HerdResponseSchema:
    return await controller.create(data=data)


@router.get(
    "",
    status_code=status.HTTP_200_OK,
    response_model=List[HerdResponseSchema],
    summary="List herds",
)
async def list_herds(
    controller: HerdController = Depends(herd_dependency),
) -> List[HerdResponseSchema]:
    return await controller.list()


@router.get(
    "/{id}",
    status_code=status.HTTP_200_OK,
    response_model=HerdResponseSchema,
    summary="Get herd by id",
)
async def get_herd(
    id: uuid.UUID,
    controller: HerdController = Depends(herd_dependency),
) -> HerdResponseSchema:
    return await controller.get_by_id(id=id)
