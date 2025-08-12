"""
Unit tests for the UserService class.
"""
import pytest
from fastapi import HTTPException

from users.schemas import UserCreate, UserResponse
from users.service import UserService


class TestUserServiceRegistration:
    """Test user registration functionality."""
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_create_user_success(self, db_session, sample_user_create):
        """Test successful user creation."""
        # Act
        result = UserService.create_user(db_session, sample_user_create)
        
        # Assert
        assert isinstance(result, UserResponse)
        assert result.email == sample_user_create.email
        assert result.username == sample_user_create.username
        assert result.id is not None
        assert result.created_at is not None
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_create_user_duplicate_email(self, db_session, sample_user_create):
        """Test creating user with duplicate email raises exception."""
        # Arrange
        UserService.create_user(db_session, sample_user_create)
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            UserService.create_user(db_session, sample_user_create)
        
        assert exc_info.value.status_code == 400
        assert "Email already registered" in str(exc_info.value.detail)
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_create_user_duplicate_username(self, db_session, sample_user_data):
        """Test creating user with duplicate username raises exception."""
        # Arrange
        first_user = UserCreate(**sample_user_data)
        UserService.create_user(db_session, first_user)
        
        # Create second user with same username but different email
        second_user_data = sample_user_data.copy()
        second_user_data["email"] = "different@example.com"
        second_user = UserCreate(**second_user_data)
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            UserService.create_user(db_session, second_user)
        
        assert exc_info.value.status_code == 400
        assert "Username already taken" in str(exc_info.value.detail)
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_create_user_password_hashed(self, db_session, sample_user_create):
        """Test that user password is properly hashed."""
        # Act
        result = UserService.create_user(db_session, sample_user_create)
        
        # Assert - Get the user from database
        db_user = UserService.get_user_by_email(db_session, result.email)
        assert db_user.hashed_password != sample_user_create.password
        assert db_user.hashed_password.startswith("$2b$")  # bcrypt hash format


class TestUserServiceQueries:
    """Test user query functionality."""
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_email_exists(self, db_session, created_user):
        """Test getting user by email when user exists."""
        # Act
        result = UserService.get_user_by_email(db_session, created_user.email)
        
        # Assert
        assert result is not None
        assert result.email == created_user.email
        assert result.username == created_user.username
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_email_not_exists(self, db_session):
        """Test getting user by email when user doesn't exist."""
        # Act
        result = UserService.get_user_by_email(db_session, "nonexistent@example.com")
        
        # Assert
        assert result is None
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_username_exists(self, db_session, created_user):
        """Test getting user by username when user exists."""
        # Act
        result = UserService.get_user_by_username(db_session, created_user.username)
        
        # Assert
        assert result is not None
        assert result.email == created_user.email
        assert result.username == created_user.username
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_username_not_exists(self, db_session):
        """Test getting user by username when user doesn't exist."""
        # Act
        result = UserService.get_user_by_username(db_session, "nonexistentuser")
        
        # Assert
        assert result is None
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_id_exists(self, db_session, created_user):
        """Test getting user by ID when user exists."""
        # Act
        result = UserService.get_user_by_id(db_session, created_user.id)
        
        # Assert
        assert result is not None
        assert result.id == created_user.id
        assert result.email == created_user.email
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_by_id_not_exists(self, db_session):
        """Test getting user by ID when user doesn't exist."""
        # Act
        result = UserService.get_user_by_id(db_session, 99999)
        
        # Assert
        assert result is None


class TestUserServiceAuthentication:
    """Test user authentication functionality."""
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_authenticate_user_success(self, db_session, created_user, sample_user_data):
        """Test successful user authentication."""
        # Act
        result = UserService.authenticate_user(
            db_session, 
            created_user.email, 
            sample_user_data["password"]
        )
        
        # Assert
        assert result is not None
        assert result.email == created_user.email
        assert result.username == created_user.username
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_authenticate_user_wrong_password(self, db_session, created_user):
        """Test authentication with wrong password."""
        # Act
        result = UserService.authenticate_user(
            db_session, 
            created_user.email, 
            "wrongpassword"
        )
        
        # Assert
        assert result is None
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_authenticate_user_nonexistent_email(self, db_session):
        """Test authentication with non-existent email."""
        # Act
        result = UserService.authenticate_user(
            db_session, 
            "nonexistent@example.com", 
            "anypassword"
        )
        
        # Assert
        assert result is None
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_login_user_success(self, db_session, created_user, sample_user_data):
        """Test successful user login."""
        # Act
        result = UserService.login_user(
            db_session, 
            created_user.email, 
            sample_user_data["password"]
        )
        
        # Assert
        assert result.access_token is not None
        assert result.token_type == "bearer"
        assert len(result.access_token) > 0
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_login_user_invalid_credentials(self, db_session, created_user):
        """Test login with invalid credentials raises exception."""
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            UserService.login_user(db_session, created_user.email, "wrongpassword")
        
        assert exc_info.value.status_code == 401
        assert "Incorrect email or password" in str(exc_info.value.detail)


class TestUserServiceProfile:
    """Test user profile functionality."""
    
    @pytest.mark.unit
    @pytest.mark.service
    def test_get_user_profile(self, created_user):
        """Test getting user profile."""
        # Arrange
        from users.models import User
        user_model = User(
            id=created_user.id,
            email=created_user.email,
            username=created_user.username,
            hashed_password="hashed",
            role=created_user.role,
            created_at=created_user.created_at
        )
        
        # Act
        result = UserService.get_user_profile(user_model)
        
        # Assert
        assert isinstance(result, UserResponse)
        assert result.id == created_user.id
        assert result.email == created_user.email
        assert result.username == created_user.username
        assert result.role == created_user.role
        assert result.created_at == created_user.created_at


class TestUserServiceTokenGeneration:
    """Test token generation functionality."""
    
    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.auth
    def test_create_access_token_for_user(self, created_user):
        """Test creating access token for user."""
        # Arrange
        from users.models import User
        user_model = User(
            id=created_user.id,
            email=created_user.email,
            username=created_user.username,
            hashed_password="hashed"
        )
        
        # Act
        result = UserService.create_access_token_for_user(user_model)
        
        # Assert
        assert result.access_token is not None
        assert result.token_type == "bearer"
        assert len(result.access_token) > 0
        
        # Verify token can be decoded
        from users.auth import verify_token
        from fastapi import HTTPException
        credentials_exception = HTTPException(status_code=401, detail="Test")
        token_data = verify_token(result.access_token, credentials_exception)
        assert token_data.email == user_model.email


class TestUserServiceAdminMethods:
    """Test admin-specific methods in UserService."""

    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.admin
    def test_get_all_users_success(self, db_session, user_factory):
        """Test getting all users successfully."""
        # Arrange
        # Create multiple users using the factory
        users_data = [user_factory.build() for _ in range(3)]
        created_users = []
        
        for user_data in users_data:
            created_user = UserService.create_user(db_session, user_data)
            created_users.append(created_user)
        
        # Act
        result = UserService.get_all_users(db_session)
        
        # Assert
        assert len(result) == 3
        assert all(isinstance(user, UserResponse) for user in result)
        
        # Verify all created users are in the result
        result_emails = {user.email for user in result}
        created_emails = {user.email for user in created_users}
        assert result_emails == created_emails

    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.admin
    def test_get_all_users_empty_database(self, db_session):
        """Test getting all users when database is empty."""
        # Act
        result = UserService.get_all_users(db_session)
        
        # Assert
        assert result == []

    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.admin
    def test_get_all_users_includes_all_roles(self, db_session, user_factory):
        """Test that get_all_users includes users of all roles."""
        # Arrange
        from users.models import UserRole
        
        # Create users with different roles
        regular_user_data = user_factory.build()
        admin_user_data = user_factory.build(role=UserRole.ADMIN)
        
        regular_user = UserService.create_user(db_session, regular_user_data)
        admin_user = UserService.create_user(db_session, admin_user_data)
        
        # Act
        result = UserService.get_all_users(db_session)
        
        # Assert
        assert len(result) == 2
        
        # Find users by role in result
        result_roles = {user.role for user in result}
        assert UserRole.USER in result_roles
        assert UserRole.ADMIN in result_roles

    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.admin
    def test_get_all_users_response_format(self, db_session, user_factory):
        """Test that get_all_users returns properly formatted UserResponse objects."""
        # Arrange
        from users.models import UserRole
        user_data = user_factory.build(role=UserRole.ADMIN)
        created_user = UserService.create_user(db_session, user_data)
        
        # Act
        result = UserService.get_all_users(db_session)
        
        # Assert
        assert len(result) == 1
        user_response = result[0]
        
        # Verify all required fields are present
        assert user_response.id == created_user.id
        assert user_response.email == created_user.email
        assert user_response.username == created_user.username
        assert user_response.role == created_user.role
        assert user_response.created_at == created_user.created_at
        
        # Verify it's a UserResponse object
        assert isinstance(user_response, UserResponse)

    @pytest.mark.unit
    @pytest.mark.service
    @pytest.mark.admin
    def test_get_all_users_performance_with_many_users(self, db_session, user_factory):
        """Test get_all_users performance with many users."""
        import time
        
        # Arrange - Create 50 users
        users_data = [user_factory.build() for _ in range(50)]
        for user_data in users_data:
            UserService.create_user(db_session, user_data)
        
        # Act
        start_time = time.time()
        result = UserService.get_all_users(db_session)
        execution_time = time.time() - start_time
        
        # Assert
        assert len(result) == 50
        assert execution_time < 1.0  # Should complete within 1 second
        assert all(isinstance(user, UserResponse) for user in result)