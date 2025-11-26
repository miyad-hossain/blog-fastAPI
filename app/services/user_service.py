"""
User Service
"""
from sqlalchemy.orm import Session

from app.core.security import verify_password, get_password_hash
from app.core.exceptions import BadRequestException, NotFoundException
from app.models.user import User
from app.repositories.user_repository import user_repository
from app.schemas.user import UserUpdate, UserPasswordUpdate


class UserService:
    """Service for user management operations"""
    
    def get_profile(self, db: Session, user_id: int) -> User:
        """
        Get user profile
        
        Args:
            db: Database session
            user_id: User ID
            
        Returns:
            User instance
            
        Raises:
            NotFoundException: If user not found
        """
        user = user_repository.get(db, user_id)
        
        if not user:
            raise NotFoundException("User not found")
        
        return user
    
    def update_profile(
        self, 
        db: Session, 
        user_id: int, 
        update_data: UserUpdate
    ) -> User:
        """
        Update user profile
        
        Args:
            db: Database session
            user_id: User ID
            update_data: Profile update data
            
        Returns:
            Updated user instance
            
        Raises:
            NotFoundException: If user not found
            BadRequestException: If email already exists
        """
        user = user_repository.get(db, user_id)
        
        if not user:
            raise NotFoundException("User not found")
        
        # Check if email is being updated and already exists
        if update_data.email and update_data.email != user.email:
            existing_user = user_repository.get_by_email(db, update_data.email)
            if existing_user:
                raise BadRequestException("Email already in use")
        
        # Update user
        updated_user = user_repository.update(db, user, update_data)
        
        return updated_user
    
    def change_password(
        self, 
        db: Session, 
        user_id: int, 
        password_data: UserPasswordUpdate
    ) -> bool:
        """
        Change user password
        
        Args:
            db: Database session
            user_id: User ID
            password_data: Password change data
            
        Returns:
            True if successful
            
        Raises:
            NotFoundException: If user not found
            BadRequestException: If current password is incorrect
        """
        user = user_repository.get(db, user_id)
        
        if not user:
            raise NotFoundException("User not found")
        
        # Verify current password
        if not verify_password(password_data.current_password, user.hashed_password):
            raise BadRequestException("Current password is incorrect")
        
        # Hash new password
        new_hashed_password = get_password_hash(password_data.new_password)
        
        # Update password
        user.hashed_password = new_hashed_password
        db.commit()
        
        return True


# Create global instance
user_service = UserService()
