# Backend/auth_dependencies.py
from fastapi import HTTPException, Request, status

from Backend.auth_utils import verify_token


def get_current_user(request: Request) -> dict:
    """Read the session token from the HttpOnly cookie and verify it."""
    token = request.cookies.get("access_token")
    payload = verify_token(token) if token else None
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired session",
        )
    return payload
