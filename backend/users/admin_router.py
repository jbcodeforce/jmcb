from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
from users.schemas import UserResponse
from users.service import UserService
from users.auth import get_current_admin_user
from users.models import User, UserRole

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/users", response_model=List[UserResponse])
def get_all_users(db: Session = Depends(get_db), admin_user: User = Depends(get_current_admin_user)):
    """
    Get all registered users (admin only).
    
    Requires admin authentication token.
    Returns a list of all users in the system.
    """
    return UserService.get_all_users(db)

@router.get("/users/{user_id}", response_model=UserResponse)
def get_user_by_id_admin(user_id: int, db: Session = Depends(get_db), admin_user: User = Depends(get_current_admin_user)):
    """
    Get any user by ID (admin only).
    
    Requires admin authentication token.
    Allows admins to view any user's profile information.
    """
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserService.get_user_profile(user)

@router.patch("/users/{user_id}/role", response_model=UserResponse)
def update_user_role(
    user_id: int, 
    new_role: UserRole,
    db: Session = Depends(get_db), 
    admin_user: User = Depends(get_current_admin_user)
):
    """
    Update a user's role (admin only).
    
    Requires admin authentication token.
    Allows admins to promote users to admin or demote them to regular users.
    """
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Prevent self-demotion (admin can't remove their own admin status)
    if user.id == admin_user.id and new_role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot remove admin role from yourself"
        )
    
    # Update user role
    user.role = new_role
    db.commit()
    db.refresh(user)
    
    return UserService.get_user_profile(user)

@router.delete("/users/{user_id}")
def delete_user_admin(
    user_id: int,
    db: Session = Depends(get_db), 
    admin_user: User = Depends(get_current_admin_user)
):
    """
    Delete a user (admin only).
    
    Requires admin authentication token.
    Allows admins to delete user accounts.
    """
    user = UserService.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Prevent self-deletion
    if user.id == admin_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot delete your own account"
        )
    
    # Delete user
    db.delete(user)
    db.commit()
    
    return {"message": f"User {user.username} has been deleted successfully"}