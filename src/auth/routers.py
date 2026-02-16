from fastapi import APIRouter, Depends, Body
from starlette import status

from src.auth.controllers import AuthController
from src.auth.dependencies import auth_dependency
from src.auth.schemas import TokenResponse, TokenRequest

router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
    summary="get token based user login",
    response_model=TokenResponse,
)
async def login_route(
    credentials: TokenRequest,
    controller: AuthController = Depends(auth_dependency),
) -> TokenResponse:
    return await controller.login(credentials=credentials)


@router.post(
    "/refresh",
    status_code=status.HTTP_200_OK,
    summary="refresh token",
    response_model=TokenResponse,
)
async def refresh_token_route(
    controller: AuthController = Depends(auth_dependency),
    refresh_token: str = Body(..., description="refresh token"),
) -> TokenResponse:
    return await controller.refresh_token(refresh_token=refresh_token)


@router.post(
    "/logout",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="logout",
)
async def logout_route(
    controller: AuthController = Depends(auth_dependency),
    refresh_token: str = Body(..., description="refresh token"),
) -> None:
    await controller.logout(refresh_token=refresh_token)