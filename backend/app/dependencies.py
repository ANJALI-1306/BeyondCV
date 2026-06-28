from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from typing import Optional
from loguru import logger

security = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> dict:
    """
    Dependency for authentication.
    For now, this is a placeholder. In Phase 6, we'll implement proper JWT authentication.
    """
    # Placeholder authentication logic
    # In Phase 6, this will validate JWT tokens
    return {"user_id": "temp_user", "role": "recruiter"}


async def verify_recruiter(current_user: dict = Depends(get_current_user)) -> dict:
    """Verify the user has recruiter role."""
    if current_user.get("role") != "recruiter":
        logger.warning(f"Unauthorized access attempt by user: {current_user.get('user_id')}")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized. Recruiter role required."
        )
    return current_user
