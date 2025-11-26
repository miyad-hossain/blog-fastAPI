"""
Like Schemas
"""
from datetime import datetime
from pydantic import BaseModel, ConfigDict


class LikeCreate(BaseModel):
    """Schema for creating a like/dislike"""
    is_like: bool  # True for like, False for dislike


class LikeResponse(BaseModel):
    """Schema for like response"""
    id: int
    user_id: int
    blog_post_id: int
    is_like: bool
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class LikeStats(BaseModel):
    """Schema for like/dislike statistics"""
    blog_post_id: int
    likes_count: int
    dislikes_count: int
    total_reactions: int
