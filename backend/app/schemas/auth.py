from pydantic import BaseModel, Field
from typing import Optional


class LoginRequest(BaseModel):
    """Request schema for user login."""
    username: str = Field(..., description="Username")
    password: str = Field(..., description="Password")


class TokenResponse(BaseModel):
    """Response schema for authentication token."""
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type")
    username: str = Field(..., description="Username")


class UserResponse(BaseModel):
    """Response schema for user information."""
    username: str = Field(..., description="Username")
    email: str = Field(..., description="User email")
