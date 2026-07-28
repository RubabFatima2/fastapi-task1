from app.repository.auth_repository import (
    signup_user,
    login_user,
    get_user,
    logout_user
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


def get_profile(token: str):
    try:
        response = get_user(token)
        return response
    except Exception:
        return None

def logout():
    return logout_user()

