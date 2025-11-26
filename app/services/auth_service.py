"""
Authentication Service
"""
from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy.orm import Session

from app.core.security import (
    verify_password, 
    get_password_hash, 
    create_access_token, 
    create_refresh_token,
    decode_token,
    verify_token_type
)
from app.core.exceptions import UnauthorizedException, ConflictException, BadRequestException
from app.models.user import User, UserRole
from app.models.token_blacklist import TokenBlacklist
from app.repositories.user_repository import user_repository
from app.schemas.user import UserCreate, UserLogin
from app.schemas.token import Token


class AuthService:
    """Service for authentication operations"""
    
    def signup(self, db: Session, user_data: UserCreate) -> User:
        """
        Register a new user
        
        Args:
            db: Database session
            user_data: User registration data
            
        Returns:
            Created user instance
            
        Raises:
            ConflictException: If email or username already exists
        """
        # Check if email already exists
        if user_repository.get_by_email(db, user_data.email):
            raise ConflictException("Email already registered")
        
        # Check if username already exists
        if user_repository.get_by_username(db, user_data.username):
            raise ConflictException("Username already taken")
        
        # Hash password
        hashed_password = get_password_hash(user_data.password)
        
        # Create user
        user_dict = user_data.model_dump(exclude={"password"})
        user_dict["hashed_password"] = hashed_password
        user_dict["role"] = UserRole.USER  # Default role
        
        return user_repository.create_user(db, user_dict)
    
    def login(self, db: Session, credentials: UserLogin) -> Token:
        """
        Authenticate user and return tokens
        
        Args:
            db: Database session
            credentials: Login credentials
            
        Returns:
            Access and refresh tokens
            
        Raises:
            UnauthorizedException: If credentials are invalid
        """
        # Get user by username
        user = user_repository.get_by_username(db, credentials.username)
        
        if not user:
            raise UnauthorizedException("Incorrect username or password")
        
        # Verify password
        if not verify_password(credentials.password, user.hashed_password):
            raise UnauthorizedException("Incorrect username or password")
        
        # Check if user is active
        if not user.is_active:
            raise UnauthorizedException("User account is inactive")
        
        # Create tokens
        token_data = {
            "sub": str(user.id),
            "username": user.username,
            "role": user.role.value
        }
        
        access_token = create_access_token(token_data)
        refresh_token = create_refresh_token(token_data)
        
        return Token(
            access_token=access_token,
            refresh_token=refresh_token
        )
    
    def logout(self, db: Session, token: str) -> bool:
        """
        Logout user by blacklisting the token
        
        Args:
            db: Database session
            token: JWT token to blacklist
            
        Returns:
            True if successful
        """
        # Decode token to get expiration
        payload = decode_token(token)
        
        if not payload:
            raise UnauthorizedException("Invalid token")
        
        # Add token to blacklist
        expires_at = datetime.fromtimestamp(payload.get("exp"))
        
        blacklisted_token = TokenBlacklist(
            token=token,
            expires_at=expires_at
        )
        
        db.add(blacklisted_token)
        db.commit()
        
        return True
    
    def refresh_access_token(self, db: Session, refresh_token: str) -> Token:
        """
        Refresh access token using refresh token
        
        Args:
            db: Database session
            refresh_token: Refresh token
            
        Returns:
            New access and refresh tokens
            
        Raises:
            UnauthorizedException: If refresh token is invalid
        """
        # Decode refresh token
        payload = decode_token(refresh_token)
        
        if not payload:
            raise UnauthorizedException("Invalid refresh token")
        
        # Verify token type
        if not verify_token_type(payload, "refresh"):
            raise UnauthorizedException("Invalid token type")
        
        # Check if token is blacklisted
        if self.is_token_blacklisted(db, refresh_token):
            raise UnauthorizedException("Token has been revoked")
        
        # Get user
        user_id = int(payload.get("sub"))
        user = user_repository.get(db, user_id)
        
        if not user or not user.is_active:
            raise UnauthorizedException("User not found or inactive")
        
        # Create new tokens
        token_data = {
            "sub": str(user.id),
            "username": user.username,
            "role": user.role.value
        }
        
        new_access_token = create_access_token(token_data)
        new_refresh_token = create_refresh_token(token_data)
        
        # Blacklist old refresh token
        self.logout(db, refresh_token)
        
        return Token(
            access_token=new_access_token,
            refresh_token=new_refresh_token
        )
    
    def is_token_blacklisted(self, db: Session, token: str) -> bool:
        """
        Check if token is blacklisted
        
        Args:
            db: Database session
            token: JWT token
            
        Returns:
            True if blacklisted, False otherwise
        """
        blacklisted = db.query(TokenBlacklist).filter(
            TokenBlacklist.token == token
        ).first()
        
        return blacklisted is not None
    
    def get_current_user(self, db: Session, token: str) -> User:
        """
        Get current user from token
        
        Args:
            db: Database session
            token: JWT token
            
        Returns:
            User instance
            
        Raises:
            UnauthorizedException: If token is invalid or user not found
        """
        # Decode token
        payload = decode_token(token)
        
        if not payload:
            raise UnauthorizedException("Could not validate credentials")
        
        # Verify token type
        if not verify_token_type(payload, "access"):
            raise UnauthorizedException("Invalid token type")
        
        # Check if token is blacklisted
        if self.is_token_blacklisted(db, token):
            raise UnauthorizedException("Token has been revoked")
        
        # Get user
        user_id = int(payload.get("sub"))
        user = user_repository.get(db, user_id)
        
        if not user:
            raise UnauthorizedException("User not found")
        
        return user


# Create global instance
auth_service = AuthService()
