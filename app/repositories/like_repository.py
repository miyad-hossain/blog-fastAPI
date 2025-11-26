"""
Like Repository
"""
from typing import Optional, Dict
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.like import Like
from app.schemas.like import LikeCreate
from app.repositories.base import BaseRepository


class LikeRepository(BaseRepository[Like, LikeCreate, LikeCreate]):
    """Repository for Like model"""
    
    def __init__(self):
        super().__init__(Like)
    
    def get_user_like(
        self, 
        db: Session, 
        user_id: int, 
        blog_post_id: int
    ) -> Optional[Like]:
        """
        Get user's like/dislike for a specific post
        
        Args:
            db: Database session
            user_id: User ID
            blog_post_id: Blog post ID
            
        Returns:
            Like instance or None
        """
        return db.query(Like).filter(
            Like.user_id == user_id,
            Like.blog_post_id == blog_post_id
        ).first()
    
    def get_like_stats(self, db: Session, blog_post_id: int) -> Dict[str, int]:
        """
        Get like/dislike statistics for a blog post
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            
        Returns:
            Dictionary with likes_count, dislikes_count, total_reactions
        """
        likes_count = db.query(func.count(Like.id)).filter(
            Like.blog_post_id == blog_post_id,
            Like.is_like == True
        ).scalar() or 0
        
        dislikes_count = db.query(func.count(Like.id)).filter(
            Like.blog_post_id == blog_post_id,
            Like.is_like == False
        ).scalar() or 0
        
        return {
            "likes_count": likes_count,
            "dislikes_count": dislikes_count,
            "total_reactions": likes_count + dislikes_count
        }
    
    def create_or_update_like(
        self, 
        db: Session, 
        user_id: int, 
        blog_post_id: int, 
        is_like: bool
    ) -> Like:
        """
        Create a new like or update existing one
        
        Args:
            db: Database session
            user_id: User ID
            blog_post_id: Blog post ID
            is_like: True for like, False for dislike
            
        Returns:
            Like instance
        """
        existing_like = self.get_user_like(db, user_id, blog_post_id)
        
        if existing_like:
            existing_like.is_like = is_like
            db.commit()
            db.refresh(existing_like)
            return existing_like
        else:
            db_like = Like(
                user_id=user_id,
                blog_post_id=blog_post_id,
                is_like=is_like
            )
            db.add(db_like)
            db.commit()
            db.refresh(db_like)
            return db_like
    
    def remove_like(
        self, 
        db: Session, 
        user_id: int, 
        blog_post_id: int
    ) -> bool:
        """
        Remove user's like/dislike from a post
        
        Args:
            db: Database session
            user_id: User ID
            blog_post_id: Blog post ID
            
        Returns:
            True if removed, False if not found
        """
        existing_like = self.get_user_like(db, user_id, blog_post_id)
        
        if existing_like:
            db.delete(existing_like)
            db.commit()
            return True
        return False


# Create global instance
like_repository = LikeRepository()
