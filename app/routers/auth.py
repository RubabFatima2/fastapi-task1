from fastapi import APIRouter, HTTPException, status

from app.schemas.auth import LoginRequest, SignupRequest, UserResponse, TokenResponse, LogoutRequest
from app.services.auth_service import login, register

from fastapi import Depends, Response
from app.dependencies.security import security
from fastapi import Depends
from app.dependencies.auth import get_current_user
from app.services.auth_service import logout

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def signup(user: SignupRequest):
    try:
        response = register(user.email, user.password)

        return UserResponse(
            id=response.user.id,
            email=response.user.email,
            )

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )


@router.post("/login",response_model=TokenResponse)
async def signin(user: LoginRequest):
    try:
        response = login(user.email, user.password)

        return TokenResponse(
    access_token=response.session.access_token,
    refresh_token=response.session.refresh_token,
)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )

    except PermissionError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
        )


@router.post("/logout", status_code=204)
def signout(
    body: LogoutRequest,
    credentials: HTTPAuthorizationCredentials = Depends(get_current_user)
):
    access_token = credentials.credentials
    try:
        logout(access_token, body.refresh_token)
    except PermissionError as e:
        raise HTTPException(status_code=401, detail=str(e))
    return Response(status_code=204)