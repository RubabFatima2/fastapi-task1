from app.repository.auth_repository import (
    signup_user,
    login_user,
)


def register(email: str, password: str):
    if not email or not password:
        raise ValueError("Email and password are required")

    response = signup_user(email, password)

    return response


def login(email: str, password: str):
    if not email or not password:
        raise ValueError("Email and password are required")

    try:
        response = login_user(email, password)
        return response

    except Exception:
        raise PermissionError("Invalid login credentials")