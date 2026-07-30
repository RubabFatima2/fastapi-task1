from app.repository.auth_repository import (
    signup_user,
    login_user,
    get_user,
    logout_user
)


def register(email: str, password: str):
    if not email or not password:
        raise ValueError("Email and password are required")

    try:
        response = signup_user(email, password)
    except Exception as e:
        raise ValueError(str(e))
    if response is None or response.user is None:
        raise ValueError("Unable to complete signup with this email")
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

def logout(access_token: str, refresh_token: str):
    try:
        return logout_user(access_token, refresh_token)
    except Exception:
        raise PermissionError("Unable to log out session")