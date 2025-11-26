"""
Blog Post Routes
"""
from typing import Optional
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
import math

from app.database import get_db
from app.dependencies import require_admin, get_optional_user
from app.schemas.blog_post import (
    BlogPostCreate, 
    BlogPostUpdate, 
    BlogPostResponse, 
    BlogPostList
)
from app.services.blog_post_service import blog_post_service
from app.models.user import User
from app.config import settings

router = APIRouter(prefix="/posts", tags=["Blog Posts"])


@router.post(
    "",
    response_model=BlogPostResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new blog post (Admin only)"
)
def create_blog_post(
    post_data: BlogPostCreate,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """
    Create a new blog post.
    
    **Admin only**
    
    - **title**: Blog post title
    - **content**: Blog post content
    - **is_published**: Whether the post is published (default: true)
    """
    return blog_post_service.create_post(db, post_data, admin_user)


@router.get(
    "",
    response_model=BlogPostList,
    summary="Get all blog posts (Public)"
)
def get_all_blog_posts(
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(
        settings.DEFAULT_PAGE_SIZE, 
        ge=1, 
        le=settings.MAX_PAGE_SIZE, 
        description="Items per page"
    ),
    db: Session = Depends(get_db)
):
    """
    Get all published blog posts with pagination.
    
    **Public endpoint** - No authentication required.
    
    - **page**: Page number (default: 1)
    - **page_size**: Number of items per page (default: 10, max: 100)
    """
    posts, total = blog_post_service.get_all_posts(db, page, page_size)
    
    total_pages = math.ceil(total / page_size) if total > 0 else 0
    
    return BlogPostList(
        items=posts,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.get(
    "/search",
    response_model=BlogPostList,
    summary="Search blog posts (Public)"
)
def search_blog_posts(
    q: str = Query(..., min_length=1, description="Search query"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(
        settings.DEFAULT_PAGE_SIZE, 
        ge=1, 
        le=settings.MAX_PAGE_SIZE, 
        description="Items per page"
    ),
    db: Session = Depends(get_db)
):
    """
    Search blog posts by title or content.
    
    **Public endpoint** - No authentication required.
    
    - **q**: Search query
    - **page**: Page number (default: 1)
    - **page_size**: Number of items per page (default: 10, max: 100)
    """
    posts, total = blog_post_service.search_posts(db, q, page, page_size)
    
    total_pages = math.ceil(total / page_size) if total > 0 else 0
    
    return BlogPostList(
        items=posts,
        total=total,
        page=page,
        page_size=page_size,
        total_pages=total_pages
    )


@router.get(
    "/{post_id}",
    response_model=BlogPostResponse,
    summary="Get a single blog post (Public)"
)
def get_blog_post(
    post_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a single blog post by ID.
    
    **Public endpoint** - No authentication required.
    
    - **post_id**: Blog post ID
    """
    return blog_post_service.get_post_by_id(db, post_id)


@router.put(
    "/{post_id}",
    response_model=BlogPostResponse,
    summary="Update a blog post (Admin only)"
)
def update_blog_post(
    post_id: int,
    update_data: BlogPostUpdate,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """
    Update a blog post.
    
    **Admin only**
    
    - **post_id**: Blog post ID
    - **title**: New title (optional)
    - **content**: New content (optional)
    - **is_published**: New publication status (optional)
    """
    return blog_post_service.update_post(db, post_id, update_data, admin_user)


@router.delete(
    "/{post_id}",
    status_code=status.HTTP_200_OK,
    summary="Delete a blog post (Admin only)"
)
def delete_blog_post(
    post_id: int,
    admin_user: User = Depends(require_admin),
    db: Session = Depends(get_db)
):
    """
    Delete a blog post.
    
    **Admin only**
    
    - **post_id**: Blog post ID
    """
    blog_post_service.delete_post(db, post_id, admin_user)
    return {"message": "Blog post deleted successfully"}
