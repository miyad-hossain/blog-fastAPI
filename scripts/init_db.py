"""
Database Initialization Script

Creates an admin user if one doesn't exist.
Run this after creating the database and running migrations.
"""
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).resolve().parents[1]))

from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.core.security import get_password_hash
from app.config import settings
from app.repositories.user_repository import user_repository

# Import all models to ensure they're registered
from app.models.user import User, UserRole
from app.models.blog_post import BlogPost
from app.models.comment import Comment
from app.models.like import Like
from app.models.token_blacklist import TokenBlacklist


def init_db():
    """Initialize database with admin user"""
    db = SessionLocal()
    
    try:
        # Check if admin user exists
        admin_user = user_repository.get_by_email(db, settings.ADMIN_EMAIL)
        
        if admin_user:
            print(f"Admin user already exists: {admin_user.email}")
            return
        
        # Create admin user
        admin_data = {
            "email": settings.ADMIN_EMAIL,
            "username": settings.ADMIN_USERNAME,
            "hashed_password": get_password_hash(settings.ADMIN_PASSWORD),
            "full_name": settings.ADMIN_FULL_NAME,
            "role": UserRole.ADMIN,
            "is_active": True
        }
        
        admin_user = user_repository.create_user(db, admin_data)
        
        print(f"✅ Admin user created successfully!")
        print(f"   Email: {admin_user.email}")
        print(f"   Username: {admin_user.username}")
        print(f"   Password: {settings.ADMIN_PASSWORD}")
        print(f"\n⚠️  IMPORTANT: Change the admin password after first login!")
        
    except Exception as e:
        print(f"❌ Error creating admin user: {str(e)}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    print("Initializing database...")
    init_db()
    print("Done!")
