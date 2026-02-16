from fastapi import APIRouter, status, Depends, Body

from src.users.controllers import UserControllers
from src.users.dependencies import user_dependency, authenticated_user_dependency
from src.users.schemas import UserCreate, UserDecodedInfo, UserCreateResponse

router = APIRouter(prefix="/users", tags=["Users"])


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    summary="Create a new user",
    response_model=UserCreateResponse,
)
async def create_user_route(
    data: UserCreate,
    controller: UserControllers = Depends(user_dependency),
) -> UserCreateResponse:
    return await controller.create_user(data=data)


@router.get(
    "/me",
    status_code=status.HTTP_200_OK,
    summary="Get current user info",
    response_model=UserDecodedInfo,
)
async def get_current_user_info(
    controller: UserControllers = Depends(authenticated_user_dependency),
) -> UserDecodedInfo:
    return await controller.get_user_info()