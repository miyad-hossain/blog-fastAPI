"""
Blog Post Schemas
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict

from app.schemas.user import UserProfile


class BlogPostBase(BaseModel):
    """Base blog post schema"""
    title: str = Field(..., min_length=1, max_length=255)
    content: str = Field(..., min_length=1)
    is_published: bool = True


class BlogPostCreate(BlogPostBase):
    """Schema for creating a blog post"""
    pass


class BlogPostUpdate(BaseModel):
    """Schema for updating a blog post"""
    title: Optional[str] = Field(None, min_length=1, max_length=255)
    content: Optional[str] = Field(None, min_length=1)
    is_published: Optional[bool] = None


class BlogPostResponse(BlogPostBase):
    """Schema for blog post response"""
    id: int
    slug: str
    author_id: int
    author: UserProfile
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class BlogPostList(BaseModel):
    """Schema for paginated blog post list"""
    items: list[BlogPostResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
