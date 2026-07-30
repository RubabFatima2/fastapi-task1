from app.supabase import supabase


def signup_user(email: str, password: str):
    response = supabase.auth.sign_up(
        {
            "email": email,
            "password": password,
        }
    )
    return response


def login_user(email: str, password: str):
    response = supabase.auth.sign_in_with_password(
        {
            "email": email,
            "password": password,
        }
    )
    return response

def get_user(token: str):
    return supabase.auth.get_user(token)

def logout_user(access_token: str, refresh_token: str):
    supabase.auth.set_session(access_token, refresh_token)
    
    return supabase.auth.sign_out()