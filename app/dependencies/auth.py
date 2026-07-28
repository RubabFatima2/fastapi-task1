from fastapi import Header, HTTPException

from app.services.auth_service import get_profile


def get_current_user(authorization: str | None = Header(default=None)):

    if authorization is None:
        raise HTTPException(
            status_code=401,
            detail="Access token required"
        )

    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Access token required"
        )

    token = authorization.split("Bearer ")[1]

    response = get_profile(token)

    if response is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return response.user