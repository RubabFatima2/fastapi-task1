from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse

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

    if token.strip() == "":
        return JSONResponse(
            status_code=401,
            content={
                "error": "Access token required"
            }
        )

    return {
        "message": "Protected route reached.",
        "token": token
    }