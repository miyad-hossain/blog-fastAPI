"""
Like Model
"""
from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Like(Base):
    """Like/Dislike model for blog posts"""
    
    __tablename__ = "likes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    blog_post_id = Column(Integer, ForeignKey("blog_posts.id", ondelete="CASCADE"), nullable=False)
    is_like = Column(Boolean, nullable=False)  # True for like, False for dislike
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    
    # Ensure one user can only have one reaction per post
    __table_args__ = (
        UniqueConstraint('user_id', 'blog_post_id', name='unique_user_post_reaction'),
    )
    
    # Relationships
    user = relationship("User", back_populates="likes", lazy="select")
    blog_post = relationship("BlogPost", back_populates="likes", lazy="select")
    
    def __repr__(self):
        reaction = "like" if self.is_like else "dislike"
        return f"<Like(id={self.id}, user_id={self.user_id}, blog_post_id={self.blog_post_id}, {reaction})>"
