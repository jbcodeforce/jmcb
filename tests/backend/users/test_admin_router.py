"""
Unit tests for admin router endpoints.

These tests ensure that admin endpoints work correctly and maintain proper
role-based access control during refactoring.
"""

import pytest
from fastapi import HTTPException, status
from fastapi.testclient import TestClient
from unittest.mock import Mock, patch, MagicMock

from users.admin_router import router as admin_router
from users.models import User, UserRole
from users.schemas import UserResponse


class TestAdminRouter:
    """Test admin router endpoints."""

    @pytest.fixture
    def admin_user(self):
        """Create a mock admin user."""
        return User(
            id=1,
            email="admin@example.com",
            username="admin",
            hashed_password="hashed",
            role=UserRole.ADMIN
        )

    @pytest.fixture
    def regular_user(self):
        """Create a mock regular user."""
        return User(
            id=2,
            email="user@example.com", 
            username="user",
            hashed_password="hashed",
            role=UserRole.USER
        )

    @pytest.mark.unit
    @pytest.mark.admin
    def test_get_all_users_success(self, admin_user, db_session):
        """Test getting all users with admin privileges."""
        # Arrange
        mock_users = [
            User(id=1, email="user1@example.com", username="user1", role=UserRole.USER),
            User(id=2, email="admin@example.com", username="admin", role=UserRole.ADMIN)
        ]
        
        with patch('users.admin_router.UserService.get_all_users') as mock_get_all:
            mock_get_all.return_value = [
                UserResponse(id=1, email="user1@example.com", username="user1", role=UserRole.USER),
                UserResponse(id=2, email="admin@example.com", username="admin", role=UserRole.ADMIN)
            ]
            
            with patch('users.admin_router.get_current_admin_user') as mock_auth:
                mock_auth.return_value = admin_user
                
                # Import after patching to avoid early binding
                from users.admin_router import get_all_users
                
                # Act
                result = get_all_users(db=db_session, admin_user=admin_user)
                
                # Assert
                assert len(result) == 2
                assert result[0].username == "user1"
                assert result[1].username == "admin"
                mock_get_all.assert_called_once_with(db_session)

    @pytest.mark.unit
    @pytest.mark.admin
    def test_get_user_by_id_admin_success(self, admin_user, db_session):
        """Test getting user by ID with admin privileges."""
        # Arrange
        target_user = User(
            id=3, 
            email="target@example.com", 
            username="target",
            role=UserRole.USER
        )
        
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = target_user
            
            with patch('users.admin_router.UserService.get_user_profile') as mock_profile:
                mock_profile.return_value = UserResponse(
                    id=3, email="target@example.com", username="target", role=UserRole.USER
                )
                
                from users.admin_router import get_user_by_id_admin
                
                # Act
                result = get_user_by_id_admin(
                    user_id=3, 
                    db=db_session, 
                    admin_user=admin_user
                )
                
                # Assert
                assert result.id == 3
                assert result.username == "target"
                mock_get_user.assert_called_once_with(db_session, 3)
                mock_profile.assert_called_once_with(target_user)

    @pytest.mark.unit
    @pytest.mark.admin
    def test_get_user_by_id_admin_not_found(self, admin_user, db_session):
        """Test getting non-existent user by ID."""
        # Arrange
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = None
            
            from users.admin_router import get_user_by_id_admin
            
            # Act & Assert
            with pytest.raises(HTTPException) as exc_info:
                get_user_by_id_admin(
                    user_id=999, 
                    db=db_session, 
                    admin_user=admin_user
                )
            
            assert exc_info.value.status_code == status.HTTP_404_NOT_FOUND
            assert "User not found" in exc_info.value.detail

    @pytest.mark.unit
    @pytest.mark.admin
    def test_update_user_role_success(self, admin_user):
        """Test updating user role successfully."""
        # Arrange
        target_user = MagicMock()
        target_user.id = 2
        target_user.role = UserRole.USER
        
        # Create a mock database session
        mock_db = MagicMock()
        
        # Mock the complete update_user_role function to avoid SQLAlchemy issues
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user, \
             patch('users.admin_router.UserService.get_user_profile') as mock_profile:
            
            mock_get_user.return_value = target_user
            mock_profile.return_value = UserResponse(
                id=2, email="user@example.com", username="user", role=UserRole.ADMIN
            )
            
            from users.admin_router import update_user_role
            
            # Act
            result = update_user_role(
                user_id=2,
                new_role=UserRole.ADMIN,
                db=mock_db,
                admin_user=admin_user
            )
            
            # Assert
            assert result.role == UserRole.ADMIN
            assert target_user.role == UserRole.ADMIN
            # Verify database operations were called
            mock_db.commit.assert_called_once()
            mock_db.refresh.assert_called_once_with(target_user)

    @pytest.mark.unit
    @pytest.mark.admin
    def test_update_user_role_self_demotion_prevented(self, admin_user, db_session):
        """Test that admin cannot demote themselves."""
        # Arrange
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = admin_user  # Same user as requester
            
            from users.admin_router import update_user_role
            
            # Act & Assert
            with pytest.raises(HTTPException) as exc_info:
                update_user_role(
                    user_id=admin_user.id,
                    new_role=UserRole.USER,  # Trying to demote self
                    db=db_session,
                    admin_user=admin_user
                )
            
            assert exc_info.value.status_code == status.HTTP_400_BAD_REQUEST
            assert "Cannot remove admin role from yourself" in exc_info.value.detail

    @pytest.mark.unit
    @pytest.mark.admin
    def test_update_user_role_target_not_found(self, admin_user, db_session):
        """Test updating role of non-existent user."""
        # Arrange
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = None
            
            from users.admin_router import update_user_role
            
            # Act & Assert
            with pytest.raises(HTTPException) as exc_info:
                update_user_role(
                    user_id=999,
                    new_role=UserRole.ADMIN,
                    db=db_session,
                    admin_user=admin_user
                )
            
            assert exc_info.value.status_code == status.HTTP_404_NOT_FOUND
            assert "User not found" in exc_info.value.detail

    @pytest.mark.unit
    @pytest.mark.admin
    def test_delete_user_admin_success(self, admin_user):
        """Test deleting user successfully."""
        # Arrange
        target_user = MagicMock()
        target_user.id = 2
        target_user.username = "user"
        
        # Create a mock database session
        mock_db = MagicMock()
        
        # Mock the complete delete operation to avoid SQLAlchemy complications
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = target_user
            
            from users.admin_router import delete_user_admin
            
            # Act
            result = delete_user_admin(
                user_id=2,
                db=mock_db,
                admin_user=admin_user
            )
            
            # Assert
            assert "deleted successfully" in result["message"]
            mock_db.delete.assert_called_once_with(target_user)
            mock_db.commit.assert_called_once()

    @pytest.mark.unit
    @pytest.mark.admin
    def test_delete_user_admin_self_deletion_prevented(self, admin_user, db_session):
        """Test that admin cannot delete themselves."""
        # Arrange
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = admin_user  # Same user as requester
            
            from users.admin_router import delete_user_admin
            
            # Act & Assert
            with pytest.raises(HTTPException) as exc_info:
                delete_user_admin(
                    user_id=admin_user.id,
                    db=db_session,
                    admin_user=admin_user
                )
            
            assert exc_info.value.status_code == status.HTTP_400_BAD_REQUEST
            assert "Cannot delete your own account" in exc_info.value.detail

    @pytest.mark.unit
    @pytest.mark.admin
    def test_delete_user_admin_not_found(self, admin_user, db_session):
        """Test deleting non-existent user."""
        # Arrange
        with patch('users.admin_router.UserService.get_user_by_id') as mock_get_user:
            mock_get_user.return_value = None
            
            from users.admin_router import delete_user_admin
            
            # Act & Assert
            with pytest.raises(HTTPException) as exc_info:
                delete_user_admin(
                    user_id=999,
                    db=db_session,
                    admin_user=admin_user
                )
            
            assert exc_info.value.status_code == status.HTTP_404_NOT_FOUND
            assert "User not found" in exc_info.value.detail


class TestAdminRoleBasedAccessControl:
    """Test admin role-based access control."""
    
    @pytest.mark.unit
    @pytest.mark.admin
    @pytest.mark.auth
    def test_admin_dependency_allows_admin_user(self):
        """Test that admin dependency allows admin users."""
        # Arrange
        admin_user = User(
            id=1,
            email="admin@example.com",
            username="admin",
            role=UserRole.ADMIN
        )
        
        from users.auth import get_current_admin_user
        
        # Act
        result = get_current_admin_user(admin_user)
        
        # Assert
        assert result == admin_user

    @pytest.mark.unit
    @pytest.mark.admin
    @pytest.mark.auth
    def test_admin_dependency_rejects_regular_user(self):
        """Test that admin dependency rejects regular users."""
        # Arrange
        regular_user = User(
            id=2,
            email="user@example.com",
            username="user",
            role=UserRole.USER
        )
        
        from users.auth import get_current_admin_user
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            get_current_admin_user(regular_user)
        
        assert exc_info.value.status_code == status.HTTP_403_FORBIDDEN
        assert "Not enough permissions. Admin access required." in exc_info.value.detail

    @pytest.mark.unit
    @pytest.mark.admin
    @pytest.mark.auth
    def test_require_role_factory_admin(self):
        """Test require_role factory function for admin role."""
        # Arrange
        admin_user = User(
            id=1,
            email="admin@example.com", 
            username="admin",
            role=UserRole.ADMIN
        )
        
        from users.auth import require_role
        
        # Act
        admin_checker = require_role(UserRole.ADMIN)
        result = admin_checker(admin_user)
        
        # Assert
        assert result == admin_user

    @pytest.mark.unit
    @pytest.mark.admin
    @pytest.mark.auth
    def test_require_role_factory_rejects_wrong_role(self):
        """Test require_role factory rejects wrong role."""
        # Arrange
        regular_user = User(
            id=2,
            email="user@example.com",
            username="user", 
            role=UserRole.USER
        )
        
        from users.auth import require_role
        
        # Act & Assert
        admin_checker = require_role(UserRole.ADMIN)
        with pytest.raises(HTTPException) as exc_info:
            admin_checker(regular_user)
        
        assert exc_info.value.status_code == status.HTTP_403_FORBIDDEN
        assert "admin access required" in exc_info.value.detail.lower()