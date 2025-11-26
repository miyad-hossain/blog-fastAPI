"""
User Routes
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_active_user
from app.schemas.user import UserResponse, UserUpdate, UserPasswordUpdate
from app.services.user_service import user_service
from app.models.user import User

router = APIRouter(prefix="/users", tags=["Users"])


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user profile"
)
def get_my_profile(
    current_user: User = Depends(get_current_active_user)
):
    """
    Get the current authenticated user's profile.
    
    Requires authentication.
    """
    return current_user


@router.put(
    "/me",
    response_model=UserResponse,
    summary="Update current user profile"
)
def update_my_profile(
    update_data: UserUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update the current user's profile information.
    
    - **email**: New email address (optional)
    - **full_name**: New full name (optional)
    
    Requires authentication.
    """
    return user_service.update_profile(db, current_user.id, update_data)


@router.put(
    "/me/password",
    status_code=status.HTTP_200_OK,
    summary="Change password"
)
def change_password(
    password_data: UserPasswordUpdate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Change the current user's password.
    
    - **current_password**: Current password
    - **new_password**: New password (minimum 8 characters)
    
    Requires authentication.
    """
    user_service.change_password(db, current_user.id, password_data)
    return {"message": "Password changed successfully"}
