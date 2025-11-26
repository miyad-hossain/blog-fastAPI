"""
Blog Post Repository
"""
from typing import List, Optional
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_, desc

from app.models.blog_post import BlogPost
from app.schemas.blog_post import BlogPostCreate, BlogPostUpdate
from app.repositories.base import BaseRepository


class BlogPostRepository(BaseRepository[BlogPost, BlogPostCreate, BlogPostUpdate]):
    """Repository for BlogPost model"""
    
    def __init__(self):
        super().__init__(BlogPost)
    
    def get_with_author(self, db: Session, id: int) -> Optional[BlogPost]:
        """
        Get blog post with author information
        
        Args:
            db: Database session
            id: Blog post ID
            
        Returns:
            BlogPost instance with author or None
        """
        return db.query(BlogPost).options(
            joinedload(BlogPost.author)
        ).filter(BlogPost.id == id).first()
    
    def get_published_posts(
        self, 
        db: Session, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[BlogPost]:
        """
        Get published blog posts with author information
        
        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records
            
        Returns:
            List of published blog posts
        """
        return db.query(BlogPost).options(
            joinedload(BlogPost.author)
        ).filter(
            BlogPost.is_published == True
        ).order_by(
            desc(BlogPost.created_at)
        ).offset(skip).limit(limit).all()
    
    def count_published(self, db: Session) -> int:
        """
        Count published blog posts
        
        Args:
            db: Database session
            
        Returns:
            Number of published posts
        """
        return db.query(BlogPost).filter(BlogPost.is_published == True).count()
    
    def get_by_slug(self, db: Session, slug: str) -> Optional[BlogPost]:
        """
        Get blog post by slug
        
        Args:
            db: Database session
            slug: Blog post slug
            
        Returns:
            BlogPost instance or None
        """
        return db.query(BlogPost).options(
            joinedload(BlogPost.author)
        ).filter(BlogPost.slug == slug).first()
    
    def search_posts(
        self, 
        db: Session, 
        query: str, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[BlogPost]:
        """
        Search blog posts by title or content
        
        Args:
            db: Database session
            query: Search query
            skip: Number of records to skip
            limit: Maximum number of records
            
        Returns:
            List of matching blog posts
        """
        search_term = f"%{query}%"
        return db.query(BlogPost).options(
            joinedload(BlogPost.author)
        ).filter(
            or_(
                BlogPost.title.ilike(search_term),
                BlogPost.content.ilike(search_term)
            ),
            BlogPost.is_published == True
        ).order_by(
            desc(BlogPost.created_at)
        ).offset(skip).limit(limit).all()
    
    def count_search_results(self, db: Session, query: str) -> int:
        """
        Count search results
        
        Args:
            db: Database session
            query: Search query
            
        Returns:
            Number of matching posts
        """
        search_term = f"%{query}%"
        return db.query(BlogPost).filter(
            or_(
                BlogPost.title.ilike(search_term),
                BlogPost.content.ilike(search_term)
            ),
            BlogPost.is_published == True
        ).count()
    
    def get_user_posts(
        self, 
        db: Session, 
        user_id: int, 
        skip: int = 0, 
        limit: int = 100
    ) -> List[BlogPost]:
        """
        Get blog posts by a specific user
        
        Args:
            db: Database session
            user_id: User ID
            skip: Number of records to skip
            limit: Maximum number of records
            
        Returns:
            List of user's blog posts
        """
        return db.query(BlogPost).options(
            joinedload(BlogPost.author)
        ).filter(
            BlogPost.author_id == user_id
        ).order_by(
            desc(BlogPost.created_at)
        ).offset(skip).limit(limit).all()
    
    def create_post(self, db: Session, post_data: dict) -> BlogPost:
        """
        Create a new blog post
        
        Args:
            db: Database session
            post_data: Dictionary with post data including slug
            
        Returns:
            Created blog post instance
        """
        db_post = BlogPost(**post_data)
        db.add(db_post)
        db.commit()
        db.refresh(db_post)
        return db_post


# Create global instance
blog_post_repository = BlogPostRepository()
