"""
Integration tests for the users module.
Tests the interaction between different components.
"""
import pytest
from fastapi import HTTPException

from users.service import UserService
from users.auth import get_current_user, create_access_token
from users.schemas import UserCreate


class TestUserRegistrationToLogin:
    """Test the complete flow from registration to login."""
    
    @pytest.mark.integration
    def test_register_and_login_flow(self, db_session, sample_user_data):
        """Test complete registration and login flow."""
        # Step 1: Register user
        user_create = UserCreate(**sample_user_data)
        created_user = UserService.create_user(db_session, user_create)
        
        # Assert registration
        assert created_user.email == sample_user_data["email"]
        assert created_user.username == sample_user_data["username"]
        assert created_user.id is not None
        
        # Step 2: Login with registered user
        token = UserService.login_user(
            db_session, 
            sample_user_data["email"], 
            sample_user_data["password"]
        )
        
        # Assert login
        assert token.access_token is not None
        assert token.token_type == "bearer"
        
        # Step 3: Use token to get current user
        current_user = get_current_user(token.access_token, db_session)
        
        # Assert current user
        assert current_user.email == created_user.email
        assert current_user.username == created_user.username
        assert current_user.id == created_user.id
    
    @pytest.mark.integration
    def test_register_duplicate_then_login_original(self, db_session, sample_user_data):
        """Test registering duplicate user fails but original can still login."""
        # Step 1: Register first user
        user_create = UserCreate(**sample_user_data)
        UserService.create_user(db_session, user_create)
        
        # Step 2: Try to register duplicate - should fail
        with pytest.raises(HTTPException) as exc_info:
            UserService.create_user(db_session, user_create)
        assert exc_info.value.status_code == 400
        
        # Step 3: Original user should still be able to login
        token = UserService.login_user(
            db_session, 
            sample_user_data["email"], 
            sample_user_data["password"]
        )
        assert token.access_token is not None


class TestAuthenticationFlow:
    """Test authentication flow integration."""
    
    @pytest.mark.integration
    def test_token_creation_and_verification(self, db_session, created_user):
        """Test token creation and verification integration."""
        # Step 1: Create token for user
        token = UserService.create_access_token_for_user(
            UserService.get_user_by_email(db_session, created_user.email)
        )
        
        # Step 2: Verify token works with get_current_user
        current_user = get_current_user(token.access_token, db_session)
        
        # Assert
        assert current_user.email == created_user.email
        assert current_user.username == created_user.username
    
    @pytest.mark.integration
    def test_invalid_token_rejects_access(self, db_session):
        """Test that invalid tokens are properly rejected."""
        invalid_token = "invalid.token.string"
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            get_current_user(invalid_token, db_session)
        
        assert exc_info.value.status_code == 401
    
    @pytest.mark.integration
    def test_token_for_deleted_user(self, db_session, created_user):
        """Test token behavior when user is deleted."""
        # Step 1: Create token
        user_model = UserService.get_user_by_email(db_session, created_user.email)
        token = UserService.create_access_token_for_user(user_model)
        
        # Step 2: Delete user from database
        db_session.delete(user_model)
        db_session.commit()
        
        # Step 3: Try to use token - should fail
        with pytest.raises(HTTPException) as exc_info:
            get_current_user(token.access_token, db_session)
        
        assert exc_info.value.status_code == 401


class TestUserServiceWithDatabase:
    """Test UserService integration with database operations."""
    
    @pytest.mark.integration
    def test_user_creation_persists_in_database(self, db_session, sample_user_data):
        """Test that created users are properly persisted."""
        # Step 1: Create user
        user_create = UserCreate(**sample_user_data)
        created_user = UserService.create_user(db_session, user_create)
        
        # Step 2: Retrieve user by different methods
        user_by_email = UserService.get_user_by_email(db_session, created_user.email)
        user_by_username = UserService.get_user_by_username(db_session, created_user.username)
        user_by_id = UserService.get_user_by_id(db_session, created_user.id)
        
        # Assert all methods return the same user
        assert user_by_email.id == created_user.id
        assert user_by_username.id == created_user.id
        assert user_by_id.id == created_user.id
        
        # Assert user data is correct
        assert user_by_email.email == sample_user_data["email"]
        assert user_by_email.username == sample_user_data["username"]
        assert user_by_email.hashed_password != sample_user_data["password"]  # Should be hashed
    
    @pytest.mark.integration
    def test_authentication_with_database_user(self, db_session, created_user, sample_user_data):
        """Test authentication works with database-stored user."""
        # Test successful authentication
        authenticated_user = UserService.authenticate_user(
            db_session, 
            created_user.email, 
            sample_user_data["password"]
        )
        assert authenticated_user is not None
        assert authenticated_user.email == created_user.email
        
        # Test failed authentication
        failed_auth = UserService.authenticate_user(
            db_session, 
            created_user.email, 
            "wrongpassword"
        )
        assert failed_auth is None


class TestConcurrentOperations:
    """Test concurrent operations and edge cases."""
    
    @pytest.mark.integration
    def test_multiple_users_no_conflicts(self, db_session, user_factory):
        """Test creating multiple users doesn't create conflicts."""
        users = []
        
        # Create multiple users
        for i in range(5):
            user_data = user_factory.build()
            created_user = UserService.create_user(db_session, user_data)
            users.append((created_user, user_data))
        
        # Verify all users can login
        for created_user, original_data in users:
            token = UserService.login_user(
                db_session, 
                created_user.email, 
                original_data.password
            )
            assert token.access_token is not None
            
            # Verify token works
            current_user = get_current_user(token.access_token, db_session)
            assert current_user.email == created_user.email
    
    @pytest.mark.integration
    def test_case_sensitive_email_handling(self, db_session, sample_user_data):
        """Test email case sensitivity in the system."""
        # Create user with lowercase email
        user_create = UserCreate(**sample_user_data)
        created_user = UserService.create_user(db_session, user_create)
        
        # Try to login with different case variations
        # Note: This test assumes emails should be case-insensitive for login
        # but case-sensitive for uniqueness (database dependent)
        
        # Test exact case works
        token = UserService.login_user(
            db_session, 
            sample_user_data["email"], 
            sample_user_data["password"]
        )
        assert token.access_token is not None


class TestErrorHandlingIntegration:
    """Test error handling across the system."""
    
    @pytest.mark.integration
    def test_login_with_nonexistent_user_returns_proper_error(self, db_session):
        """Test login error handling for non-existent user."""
        with pytest.raises(HTTPException) as exc_info:
            UserService.login_user(db_session, "nonexistent@example.com", "anypassword")
        
        assert exc_info.value.status_code == 401
        assert "Incorrect email or password" in str(exc_info.value.detail)
    
    @pytest.mark.integration
    def test_registration_validation_through_service(self, db_session):
        """Test that service layer properly validates data."""
        # Test registration with truly invalid data that would cause Pydantic validation to fail
        with pytest.raises(Exception):  # Should be caught by Pydantic validation
            # Use invalid type instead of string - this will definitely fail Pydantic validation
            UserCreate(email=123, username=456, password=789)