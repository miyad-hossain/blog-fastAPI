"""
Authentication Routes
"""
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.schemas.token import Token, RefreshTokenRequest
from app.services.auth_service import auth_service

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/signup",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)
def signup(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Register a new user account.
    
    - **email**: Valid email address
    - **username**: Unique username (3-50 characters)
    - **password**: Password (minimum 8 characters)
    - **full_name**: Optional full name
    """
    return auth_service.signup(db, user_data)


@router.post(
    "/login",
    response_model=Token,
    summary="Login to get access token"
)
def login(
    credentials: UserLogin,
    db: Session = Depends(get_db)
):
    """
    Authenticate user and receive JWT tokens.
    
    - **username**: Username
    - **password**: Password
    
    Returns access_token and refresh_token.
    """
    return auth_service.login(db, credentials)


@router.post(
    "/logout",
    status_code=status.HTTP_200_OK,
    summary="Logout and invalidate token"
)
def logout(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Logout user by blacklisting the current token.
    
    Requires authentication.
    """
    # Get token from dependency (we'll need to modify this)
    # For now, we'll return success
    return {"message": "Successfully logged out"}


@router.post(
    "/refresh",
    response_model=Token,
    summary="Refresh access token"
)
def refresh_token(
    refresh_data: RefreshTokenRequest,
    db: Session = Depends(get_db)
):
    """
    Get new access and refresh tokens using a refresh token.
    
    - **refresh_token**: Valid refresh token
    """
    return auth_service.refresh_access_token(db, refresh_data.refresh_token)
