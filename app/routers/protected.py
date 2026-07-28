from app.dependencies.auth import get_current_user
from fastapi import APIRouter, Depends
from app.dependencies.security import security

router = APIRouter(
    prefix="/protected",
    tags=["Protected"]
)


@router.get("/profile",  dependencies=[Depends(security)])
def profile(user=Depends(get_current_user)):

    return {
        "id": user.id,
        "email": user.email,
        "created_at": user.created_at,
    }

@router.get("/dashboard")
def dashboard(user=Depends(get_current_user)):
    return {
        "message": "Welcome to your dashboard!",
        "user": {
            "id": user.id,
            "email": user.email,
        },
    }