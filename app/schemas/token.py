"""
Token Schemas
"""
from pydantic import BaseModel


class Token(BaseModel):
    """Schema for token response"""
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token payload data"""
    user_id: int
    username: str
    role: str


class RefreshTokenRequest(BaseModel):
    """Schema for refresh token request"""
    refresh_token: str
