from typing import Optional

def validate_signup(user_id: str, password: str, confirm: str) -> Optional[str]:
    if len(user_id) < 3:
        return "User ID must be at least 3 characters."
    if len(password) < 6:
        return "Password must be at least 6 characters."
    if password != confirm:
        return "Passwords do not match."
    return None
