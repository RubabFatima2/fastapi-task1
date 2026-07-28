from fastapi import HTTPException, Depends
from fastapi.security import HTTPAuthorizationCredentials

from app.dependencies.security import security
from app.services.auth_service import get_profile


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    if credentials is None:
        raise HTTPException(
            status_code=401,
            detail="Access token required"
        )

    if credentials.scheme.lower() != "bearer":
        raise HTTPException(
            status_code=401,
            detail="Access token required"
        )

    token = credentials.credentials

    response = get_profile(token)

    if response is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return response.user