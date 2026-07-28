from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse
from app.services.auth_service import get_profile

router = APIRouter(
    prefix="/protected",
    tags=["Protected"]
)


@router.get("/profile")
def profile(authorization: str | None = Header(default=None)):

    if authorization is None:
        return JSONResponse(
            status_code=401,
            content={
                "error": "Access token required"
            }
        )

    if not authorization.startswith("Bearer "):
        return JSONResponse(
            status_code=401,
            content={
                "error": "Access token required"
            }
        )

    token = authorization.split("Bearer ")[1]

    response = get_profile(token)
    
    if response is None:
        return JSONResponse(
            status_code=401,
            content={
                "error": "Access token required"
            }
        )

    
    user = response.user

    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at,
    }