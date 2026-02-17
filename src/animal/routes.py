import uuid
from typing import List

from fastapi import APIRouter, Depends
from starlette import status

from src.animal.controllers import AnimalControllers
from src.animal.dependencies import animal_dependency
from src.animal.schemas import AnimalResponseSchema, AnimalCreateSchema

router = APIRouter(
    prefix="/animal",
    tags=["Animals"]
)


@router.post(
    "",
    summary="Create a Animal",
    status_code=status.HTTP_201_CREATED,
    response_model=AnimalResponseSchema
)
async def create_animal(
    data: AnimalCreateSchema,
    controller: AnimalControllers = Depends(animal_dependency),
) -> AnimalResponseSchema:
    return await controller.create_animal(data=data)


@router.get(
    "",
    summary="List animals",
    status_code=status.HTTP_200_OK,
    response_model=List[AnimalResponseSchema]
)
async def list_animals(
    controller: AnimalControllers = Depends(animal_dependency),
) -> List[AnimalResponseSchema]:
    return await controller.list_animals()


@router.get(
    "/{id}",
    summary="Get an Animal",
    status_code=status.HTTP_200_OK,
    response_model=AnimalResponseSchema
)
async def get_animal(
    id: uuid.UUID,
    controller: AnimalControllers = Depends(animal_dependency)
) -> AnimalResponseSchema:
    return await controller.get_by_id(id=id)