"""
Like Service
"""
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException
from app.models.like import Like
from app.models.user import User
from app.repositories.like_repository import like_repository
from app.repositories.blog_post_repository import blog_post_repository
from app.schemas.like import LikeStats


class LikeService:
    """Service for like/dislike operations"""
    
    def like_post(self, db: Session, blog_post_id: int, user: User) -> Like:
        """
        Like a blog post (authenticated users)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            user: User liking the post
            
        Returns:
            Like instance
            
        Raises:
            NotFoundException: If blog post not found
        """
        # Check if blog post exists
        post = blog_post_repository.get(db, blog_post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Create or update like
        return like_repository.create_or_update_like(db, user.id, blog_post_id, True)
    
    def dislike_post(self, db: Session, blog_post_id: int, user: User) -> Like:
        """
        Dislike a blog post (authenticated users)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            user: User disliking the post
            
        Returns:
            Like instance (with is_like=False)
            
        Raises:
            NotFoundException: If blog post not found
        """
        # Check if blog post exists
        post = blog_post_repository.get(db, blog_post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Create or update dislike
        return like_repository.create_or_update_like(db, user.id, blog_post_id, False)
    
    def remove_reaction(self, db: Session, blog_post_id: int, user: User) -> bool:
        """
        Remove like/dislike from a blog post (authenticated users)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            user: User removing the reaction
            
        Returns:
            True if removed, False if no reaction existed
            
        Raises:
            NotFoundException: If blog post not found
        """
        # Check if blog post exists
        post = blog_post_repository.get(db, blog_post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Remove like/dislike
        return like_repository.remove_like(db, user.id, blog_post_id)
    
    def get_post_stats(self, db: Session, blog_post_id: int) -> LikeStats:
        """
        Get like/dislike statistics for a blog post (public)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            
        Returns:
            Like statistics
            
        Raises:
            NotFoundException: If blog post not found
        """
        # Check if blog post exists
        post = blog_post_repository.get(db, blog_post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Get stats
        stats = like_repository.get_like_stats(db, blog_post_id)
        
        return LikeStats(
            blog_post_id=blog_post_id,
            likes_count=stats["likes_count"],
            dislikes_count=stats["dislikes_count"],
            total_reactions=stats["total_reactions"]
        )


# Create global instance
like_service = LikeService()
