"""
Comment Routes
"""
import math
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_active_user
from app.schemas.comment import CommentCreate, CommentUpdate, CommentResponse, CommentList
from app.services.comment_service import comment_service
from app.models.user import User
from app.config import settings

router = APIRouter(tags=["Comments"])


@router.post(
    "/posts/{post_id}/comments",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a comment (Authenticated)"
)
def create_comment(
    post_id: int,
    comment_data: CommentCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Create a comment on a blog post.
    
    **Requires authentication**
    
    - **post_id**: Blog post ID
    - **content**: Comment content
    """
    return comment_service.create_comment(db, post_id, comment_data, current_user)


@router.get(
    "/posts/{post_id}/comments",
    response_model=CommentList,
    summary="Get comments for a blog post (Public)"
)
def get_post_comments(
    post_id: int,
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(
        20, 
        ge=1, 
        le=settings.MAX_PAGE_SIZE, 
        description="Items per page"
    ),
    db: Session = Depends(get_db)
):
    """
    Get all comments for a blog post.
    
    **Public endpoint** - No authentication required.
    
    - **post_id**: Blog post ID
    - **page**: Page number (default: 1)
    - **page_size**: Number of items per page (default: 20, max: 100)
    """
    comments, total = comment_service.get_post_comments(db, post_id, page, page_size)
    
    return CommentList(
        items=comments,
        total=total
    )


@router.put(
    "/comments/{comment_id}",
    response_model=CommentResponse,
    summary="Update a comment (Owner only)"
)
def update_comment(
    comment_id: int,
    update_data: CommentUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update a comment.
    
    **Owner only** - You can only update your own comments.
    
    - **comment_id**: Comment ID
    - **content**: New comment content
    """
    return comment_service.update_comment(db, comment_id, update_data, current_user)


@router.delete(
    "/comments/{comment_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a comment (Owner or Admin)"
)
def delete_comment(
    comment_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Delete a comment.
    
    **Owner or Admin** - You can delete your own comments, or any comment if you're an admin.
    
    - **comment_id**: Comment ID
    """
    comment_service.delete_comment(db, comment_id, current_user)
    return {"message": "Comment deleted successfully"}
