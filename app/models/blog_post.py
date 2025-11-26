"""
Blog Post Model
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class BlogPost(Base):
    """Blog post model"""
    
    __tablename__ = "blog_posts"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    content = Column(Text, nullable=False)
    slug = Column(String(255), unique=True, index=True, nullable=False)
    author_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    is_published = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    
    # Relationships
    author = relationship("User", back_populates="blog_posts", lazy="select")
    comments = relationship("Comment", back_populates="blog_post", cascade="all, delete-orphan", lazy="select")
    likes = relationship("Like", back_populates="blog_post", cascade="all, delete-orphan", lazy="select")
    
    def __repr__(self):
        return f"<BlogPost(id={self.id}, title={self.title}, author_id={self.author_id})>"
