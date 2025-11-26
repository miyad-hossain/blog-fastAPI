"""
Comment Service
"""
from typing import List, Tuple
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException, ForbiddenException
from app.models.comment import Comment
from app.models.user import User, UserRole
from app.repositories.comment_repository import comment_repository
from app.repositories.blog_post_repository import blog_post_repository
from app.schemas.comment import CommentCreate, CommentUpdate


class CommentService:
    """Service for comment operations"""
    
    def create_comment(
        self, 
        db: Session, 
        blog_post_id: int, 
        comment_data: CommentCreate, 
        user: User
    ) -> Comment:
        """
        Create a comment on a blog post (authenticated users)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            comment_data: Comment creation data
            user: User creating the comment
            
        Returns:
            Created comment
            
        Raises:
            NotFoundException: If blog post not found
        """
        # Check if blog post exists
        post = blog_post_repository.get(db, blog_post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Create comment
        comment_dict = comment_data.model_dump()
        comment_dict["user_id"] = user.id
        comment_dict["blog_post_id"] = blog_post_id
        
        return comment_repository.create_comment(db, comment_dict)
    
    def get_post_comments(
        self, 
        db: Session, 
        blog_post_id: int,
        page: int = 1,
        page_size: int = 20
    ) -> Tuple[List[Comment], int]:
        """
        Get comments for a blog post (public)
        
        Args:
            db: Database session
            blog_post_id: Blog post ID
            page: Page number (1-indexed)
            page_size: Number of items per page
            
        Returns:
            Tuple of (list of comments, total count)
        """
        skip = (page - 1) * page_size
        
        comments = comment_repository.get_post_comments(db, blog_post_id, skip, page_size)
        total = comment_repository.count_post_comments(db, blog_post_id)
        
        return comments, total
    
    def update_comment(
        self, 
        db: Session, 
        comment_id: int, 
        update_data: CommentUpdate, 
        user: User
    ) -> Comment:
        """
        Update a comment (owner only)
        
        Args:
            db: Database session
            comment_id: Comment ID
            update_data: Update data
            user: User updating the comment
            
        Returns:
            Updated comment
            
        Raises:
            NotFoundException: If comment not found
            ForbiddenException: If user is not the owner
        """
        # Get comment
        comment = comment_repository.get(db, comment_id)
        
        if not comment:
            raise NotFoundException("Comment not found")
        
        # Check if user is the owner
        if comment.user_id != user.id:
            raise ForbiddenException("You can only update your own comments")
        
        # Update comment
        updated_comment = comment_repository.update(db, comment, update_data)
        
        return updated_comment
    
    def delete_comment(
        self, 
        db: Session, 
        comment_id: int, 
        user: User
    ) -> bool:
        """
        Delete a comment (owner or admin)
        
        Args:
            db: Database session
            comment_id: Comment ID
            user: User deleting the comment
            
        Returns:
            True if deleted
            
        Raises:
            NotFoundException: If comment not found
            ForbiddenException: If user is not owner or admin
        """
        # Get comment
        comment = comment_repository.get(db, comment_id)
        
        if not comment:
            raise NotFoundException("Comment not found")
        
        # Check if user is owner or admin
        if comment.user_id != user.id and user.role != UserRole.ADMIN:
            raise ForbiddenException("You can only delete your own comments")
        
        # Delete comment
        return comment_repository.delete(db, comment_id)


# Create global instance
comment_service = CommentService()
