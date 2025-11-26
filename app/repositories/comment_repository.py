"""
Comment Repository
"""
from typing import List
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import desc

from app.models.comment import Comment
from app.schemas.comment import CommentCreate, CommentUpdate
from app.repositories.base import BaseRepository


class CommentRepository(BaseRepository[Comment, CommentCreate, CommentUpdate]):
    """Repository for Comment model"""
    
    def __init__(self):
        super().__init__(Comment)
    
    def get_post_comments(
        self, 
        db: Session, 
        blog_post_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Comment]:
        """
        Get comments for a specific blog post
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            skip: Number of records to skip
            limit: Maximum number of records
            
        Returns:
            List of comments with user information
        """
        return db.query(Comment).options(
            joinedload(Comment.user)
        ).filter(
            Comment.blog_post_id == blog_post_id
        ).order_by(
            desc(Comment.created_at)
        ).offset(skip).limit(limit).all()
    
    def count_post_comments(self, db: Session, blog_post_id: int) -> int:
        """
        Count comments for a blog post
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            
        Returns:
            Number of comments
        """
        return db.query(Comment).filter(
            Comment.blog_post_id == blog_post_id
        ).count()
    
    def get_user_comments(
        self, 
        db: Session, 
        user_id: int,
        skip: int = 0,
        limit: int = 100
    ) -> List[Comment]:
        """
        Get comments by a specific user
        
        Args:
            db: Database session
            user_id: User ID
            skip: Number of records to skip
            limit: Maximum number of records
            
        Returns:
            List of user's comments
        """
        return db.query(Comment).options(
            joinedload(Comment.blog_post)
        ).filter(
            Comment.user_id == user_id
        ).order_by(
            desc(Comment.created_at)
        ).offset(skip).limit(limit).all()
    
    def create_comment(self, db: Session, comment_data: dict) -> Comment:
        """
        Create a new comment
        
        Args:
            db: Database session
            comment_data: Dictionary with comment data
            
        Returns:
            Created comment instance
        """
        db_comment = Comment(**comment_data)
        db.add(db_comment)
        db.commit()
        db.refresh(db_comment)
        return db_comment


# Create global instance
comment_repository = CommentRepository()
