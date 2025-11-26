"""
Blog Post Service
"""
import re
from typing import List, Tuple
from sqlalchemy.orm import Session

from app.core.exceptions import NotFoundException, ForbiddenException, ConflictException
from app.models.blog_post import BlogPost
from app.models.user import User, UserRole
from app.repositories.blog_post_repository import blog_post_repository
from app.schemas.blog_post import BlogPostCreate, BlogPostUpdate


class BlogPostService:
    """Service for blog post operations"""
    
    def create_slug(self, title: str) -> str:
        """
        Create URL-friendly slug from title
        
        Args:
            title: Blog post title
            
        Returns:
            URL-friendly slug
        """
        # Convert to lowercase
        slug = title.lower()
        
        # Replace spaces with hyphens
        slug = re.sub(r'\s+', '-', slug)
        
        # Remove special characters
        slug = re.sub(r'[^a-z0-9-]', '', slug)
        
        # Remove multiple consecutive hyphens
        slug = re.sub(r'-+', '-', slug)
        
        # Remove leading/trailing hyphens
        slug = slug.strip('-')
        
        return slug
    
    def ensure_unique_slug(self, db: Session, slug: str) -> str:
        """
        Ensure slug is unique by appending number if necessary
        
        Args:
            db: Database session
            slug: Base slug
            
        Returns:
            Unique slug
        """
        original_slug = slug
        counter = 1
        
        while blog_post_repository.get_by_slug(db, slug):
            slug = f"{original_slug}-{counter}"
            counter += 1
        
        return slug
    
    def create_post(
        self, 
        db: Session, 
        post_data: BlogPostCreate, 
        author: User
    ) -> BlogPost:
        """
        Create a new blog post (admin only)
        
        Args:
            db: Database session
            post_data: Blog post creation data
            author: User creating the post
            
        Returns:
            Created blog post
            
        Raises:
            ForbiddenException: If user is not admin
        """
        # Check if user is admin
        if author.role != UserRole.ADMIN:
            raise ForbiddenException("Only admins can create blog posts")
        
        # Create slug
        slug = self.create_slug(post_data.title)
        slug = self.ensure_unique_slug(db, slug)
        
        # Create post
        post_dict = post_data.model_dump()
        post_dict["slug"] = slug
        post_dict["author_id"] = author.id
        
        return blog_post_repository.create_post(db, post_dict)
    
    def get_all_posts(
        self, 
        db: Session, 
        page: int = 1, 
        page_size: int = 10
    ) -> Tuple[List[BlogPost], int]:
        """
        Get all published blog posts (public)
        
        Args:
            db: Database session
            page: Page number (1-indexed)
            page_size: Number of items per page
            
        Returns:
            Tuple of (list of blog posts, total count)
        """
        skip = (page - 1) * page_size
        
        posts = blog_post_repository.get_published_posts(db, skip, page_size)
        total = blog_post_repository.count_published(db)
        
        return posts, total
    
    def get_post_by_id(self, db: Session, post_id: int) -> BlogPost:
        """
        Get a single blog post by ID (public)
        
        Args:
            db: Database session
            post_id: Blog post ID
            
        Returns:
            Blog post instance
            
        Raises:
            NotFoundException: If post not found
        """
        post = blog_post_repository.get_with_author(db, post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        return post
    
    def update_post(
        self, 
        db: Session, 
        post_id: int, 
        update_data: BlogPostUpdate, 
        user: User
    ) -> BlogPost:
        """
        Update a blog post (admin only)
        
        Args:
            db: Database session
            post_id: Blog post ID
            update_data: Update data
            user: User updating the post
            
        Returns:
            Updated blog post
            
        Raises:
            NotFoundException: If post not found
            ForbiddenException: If user is not admin
        """
        # Check if user is admin
        if user.role != UserRole.ADMIN:
            raise ForbiddenException("Only admins can update blog posts")
        
        # Get post
        post = blog_post_repository.get(db, post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Update slug if title is being updated
        if update_data.title:
            new_slug = self.create_slug(update_data.title)
            if new_slug != post.slug:
                new_slug = self.ensure_unique_slug(db, new_slug)
                post.slug = new_slug
        
        # Update post
        updated_post = blog_post_repository.update(db, post, update_data)
        
        return updated_post
    
    def delete_post(self, db: Session, post_id: int, user: User) -> bool:
        """
        Delete a blog post (admin only)
        
        Args:
            db: Database session
            post_id: Blog post ID
            user: User deleting the post
            
        Returns:
            True if deleted
            
        Raises:
            NotFoundException: If post not found
            ForbiddenException: If user is not admin
        """
        # Check if user is admin
        if user.role != UserRole.ADMIN:
            raise ForbiddenException("Only admins can delete blog posts")
        
        # Check if post exists
        post = blog_post_repository.get(db, post_id)
        
        if not post:
            raise NotFoundException("Blog post not found")
        
        # Delete post
        return blog_post_repository.delete(db, post_id)
    
    def search_posts(
        self, 
        db: Session, 
        query: str, 
        page: int = 1, 
        page_size: int = 10
    ) -> Tuple[List[BlogPost], int]:
        """
        Search blog posts (public)
        
        Args:
            db: Database session
            query: Search query
            page: Page number (1-indexed)
            page_size: Number of items per page
            
        Returns:
            Tuple of (list of matching blog posts, total count)
        """
        skip = (page - 1) * page_size
        
        posts = blog_post_repository.search_posts(db, query, skip, page_size)
        total = blog_post_repository.count_search_results(db, query)
        
        return posts, total


# Create global instance
blog_post_service = BlogPostService()
