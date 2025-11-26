"""
Comment Schemas
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

from app.schemas.user import UserProfile


class CommentBase(BaseModel):
    """Base comment schema"""
    content: str = Field(..., min_length=1, max_length=1000)


class CommentCreate(CommentBase):
    """Schema for creating a comment"""
    pass


class CommentUpdate(BaseModel):
    """Schema for updating a comment"""
    content: str = Field(..., min_length=1, max_length=1000)


class CommentResponse(CommentBase):
    """Schema for comment response"""
    id: int
    user_id: int
    blog_post_id: int
    user: UserProfile
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class CommentList(BaseModel):
    """Schema for comment list"""
    items: list[CommentResponse]
    total: int
