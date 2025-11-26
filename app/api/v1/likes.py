"""
Like/Dislike Routes
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_active_user
from app.schemas.like import LikeResponse, LikeStats
from app.services.like_service import like_service
from app.models.user import User

router = APIRouter(tags=["Likes"])


@router.post(
    "/posts/{post_id}/like",
    response_model=LikeResponse,
    status_code=status.HTTP_200_OK,
    summary="Like a blog post (Authenticated)"
)
def like_post(
    post_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Like a blog post.
    
    **Requires authentication**
    
    If you already disliked this post, it will be changed to a like.
    
    - **post_id**: Blog post ID
    """
    return like_service.like_post(db, post_id, current_user)


@router.post(
    "/posts/{post_id}/dislike",
    response_model=LikeResponse,
    status_code=status.HTTP_200_OK,
    summary="Dislike a blog post (Authenticated)"
)
def dislike_post(
    post_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Dislike a blog post.
    
    **Requires authentication**
    
    If you already liked this post, it will be changed to a dislike.
    
    - **post_id**: Blog post ID
    """
    return like_service.dislike_post(db, post_id, current_user)


@router.delete(
    "/posts/{post_id}/reaction",
    status_code=status.HTTP_200_OK,
    summary="Remove like/dislike (Authenticated)"
)
def remove_reaction(
    post_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Remove your like or dislike from a blog post.
    
    **Requires authentication**
    
    - **post_id**: Blog post ID
    """
    removed = like_service.remove_reaction(db, post_id, current_user)
    
    if removed:
        return {"message": "Reaction removed successfully"}
    else:
        return {"message": "No reaction to remove"}


@router.get(
    "/posts/{post_id}/stats",
    response_model=LikeStats,
    summary="Get like/dislike statistics (Public)"
)
def get_post_stats(
    post_id: int,
    db: Session = Depends(get_db)
):
    """
    Get like and dislike statistics for a blog post.
    
    **Public endpoint** - No authentication required.
    
    - **post_id**: Blog post ID
    """
    return like_service.get_post_stats(db, post_id)
