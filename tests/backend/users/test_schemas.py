"""
Unit tests for user schemas and validation.
"""
import pytest
from datetime import datetime
from pydantic import ValidationError

from users.schemas import UserBase, UserCreate, UserResponse, UserLogin, Token, TokenData


class TestUserBaseSchema:
    """Test UserBase schema validation."""
    
    @pytest.mark.unit
    def test_user_base_valid_data(self):
        """Test UserBase with valid data."""
        data = {
            "email": "test@example.com",
            "username": "testuser"
        }
        
        # Act
        user = UserBase(**data)
        
        # Assert
        assert user.email == "test@example.com"
        assert user.username == "testuser"
    
    @pytest.mark.unit
    def test_user_base_invalid_email(self):
        """Test UserBase with invalid email."""
        data = {
            "email": "invalid-email",
            "username": "testuser"
        }
        
        # Act & Assert - Pydantic doesn't validate email format by default in this schema
        user = UserBase(**data)
        assert user.email == "invalid-email"  # Still accepts it
    
    @pytest.mark.unit
    def test_user_base_missing_fields(self):
        """Test UserBase with missing required fields."""
        # Act & Assert
        with pytest.raises(ValidationError):
            UserBase(email="test@example.com")  # Missing username
        
        with pytest.raises(ValidationError):
            UserBase(username="testuser")  # Missing email


class TestUserCreateSchema:
    """Test UserCreate schema validation."""
    
    @pytest.mark.unit
    def test_user_create_valid_data(self):
        """Test UserCreate with valid data."""
        data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "testpassword123"
        }
        
        # Act
        user = UserCreate(**data)
        
        # Assert
        assert user.email == "test@example.com"
        assert user.username == "testuser"
        assert user.password == "testpassword123"
    
    @pytest.mark.unit
    def test_user_create_missing_password(self):
        """Test UserCreate with missing password."""
        data = {
            "email": "test@example.com",
            "username": "testuser"
        }
        
        # Act & Assert
        with pytest.raises(ValidationError):
            UserCreate(**data)
    
    @pytest.mark.unit
    def test_user_create_empty_password(self):
        """Test UserCreate with empty password."""
        data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": ""
        }
        
        # Act
        user = UserCreate(**data)
        
        # Assert
        assert user.password == ""  # Empty password is allowed at schema level
    
    @pytest.mark.unit
    def test_user_create_inherits_from_user_base(self):
        """Test that UserCreate inherits UserBase properties."""
        data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "testpassword123"
        }
        
        # Act
        user = UserCreate(**data)
        
        # Assert
        assert isinstance(user, UserBase)
        assert hasattr(user, 'email')
        assert hasattr(user, 'username')
        assert hasattr(user, 'password')


class TestUserResponseSchema:
    """Test UserResponse schema validation."""
    
    @pytest.mark.unit
    def test_user_response_valid_data(self):
        """Test UserResponse with valid data."""
        from users.models import UserRole
        data = {
            "id": 1,
            "email": "test@example.com",
            "username": "testuser",
            "role": UserRole.USER,
            "created_at": datetime.now()
        }
        
        # Act
        user = UserResponse(**data)
        
        # Assert
        assert user.id == 1
        assert user.email == "test@example.com"
        assert user.username == "testuser"
        assert user.role == UserRole.USER
        assert user.created_at is not None
    
    @pytest.mark.unit
    def test_user_response_without_created_at(self):
        """Test UserResponse without created_at (optional field)."""
        from users.models import UserRole
        data = {
            "id": 1,
            "email": "test@example.com",
            "username": "testuser",
            "role": UserRole.USER
        }
        
        # Act
        user = UserResponse(**data)
        
        # Assert
        assert user.id == 1
        assert user.email == "test@example.com"
        assert user.username == "testuser"
        assert user.role == UserRole.USER
        assert user.created_at is None
    
    @pytest.mark.unit
    def test_user_response_missing_id(self):
        """Test UserResponse with missing required id."""
        data = {
            "email": "test@example.com",
            "username": "testuser"
        }
        
        # Act & Assert
        with pytest.raises(ValidationError):
            UserResponse(**data)
    
    @pytest.mark.unit
    def test_user_response_invalid_id_type(self):
        """Test UserResponse with invalid id type."""
        data = {
            "id": "not-an-integer",
            "email": "test@example.com",
            "username": "testuser"
        }
        
        # Act & Assert
        with pytest.raises(ValidationError):
            UserResponse(**data)


class TestUserLoginSchema:
    """Test UserLogin schema validation."""
    
    @pytest.mark.unit
    def test_user_login_valid_data(self):
        """Test UserLogin with valid data."""
        data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        # Act
        login = UserLogin(**data)
        
        # Assert
        assert login.email == "test@example.com"
        assert login.password == "testpassword123"
    
    @pytest.mark.unit
    def test_user_login_missing_fields(self):
        """Test UserLogin with missing required fields."""
        # Act & Assert
        with pytest.raises(ValidationError):
            UserLogin(email="test@example.com")  # Missing password
        
        with pytest.raises(ValidationError):
            UserLogin(password="testpassword123")  # Missing email


class TestTokenSchema:
    """Test Token schema validation."""
    
    @pytest.mark.unit
    def test_token_valid_data(self):
        """Test Token with valid data."""
        data = {
            "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
            "token_type": "bearer"
        }
        
        # Act
        token = Token(**data)
        
        # Assert
        assert token.access_token == "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
        assert token.token_type == "bearer"
    
    @pytest.mark.unit
    def test_token_missing_fields(self):
        """Test Token with missing required fields."""
        # Act & Assert
        with pytest.raises(ValidationError):
            Token(access_token="token123")  # Missing token_type
        
        with pytest.raises(ValidationError):
            Token(token_type="bearer")  # Missing access_token
    
    @pytest.mark.unit
    def test_token_empty_values(self):
        """Test Token with empty values."""
        data = {
            "access_token": "",
            "token_type": ""
        }
        
        # Act
        token = Token(**data)
        
        # Assert
        assert token.access_token == ""
        assert token.token_type == ""


class TestTokenDataSchema:
    """Test TokenData schema validation."""
    
    @pytest.mark.unit
    def test_token_data_valid_email(self):
        """Test TokenData with valid email."""
        data = {
            "email": "test@example.com"
        }
        
        # Act
        token_data = TokenData(**data)
        
        # Assert
        assert token_data.email == "test@example.com"
    
    @pytest.mark.unit
    def test_token_data_no_email(self):
        """Test TokenData without email (optional field)."""
        # Act
        token_data = TokenData()
        
        # Assert
        assert token_data.email is None
    
    @pytest.mark.unit
    def test_token_data_none_email(self):
        """Test TokenData with explicit None email."""
        data = {
            "email": None
        }
        
        # Act
        token_data = TokenData(**data)
        
        # Assert
        assert token_data.email is None


class TestSchemaIntegration:
    """Test schema integration and relationships."""
    
    @pytest.mark.unit
    def test_user_create_to_response_conversion(self):
        """Test converting UserCreate data to UserResponse."""
        create_data = {
            "email": "test@example.com",
            "username": "testuser",
            "password": "testpassword123"
        }
        
        user_create = UserCreate(**create_data)
        
        # Simulate what happens after user creation
        response_data = {
            "id": 1,
            "email": user_create.email,
            "username": user_create.username,
            "role": user_create.role,  # Include role from create
            "created_at": datetime.now()
        }
        
        # Act
        user_response = UserResponse(**response_data)
        
        # Assert
        assert user_response.email == user_create.email
        assert user_response.username == user_create.username
        assert user_response.role == user_create.role
        assert user_response.id is not None
        assert user_response.created_at is not None
    
    @pytest.mark.unit
    def test_schema_json_serialization(self):
        """Test that schemas can be serialized to JSON."""
        from users.models import UserRole
        # Arrange
        user_response = UserResponse(
            id=1,
            email="test@example.com",
            username="testuser",
            role=UserRole.USER,
            created_at=datetime.now()
        )
        
        token = Token(
            access_token="abc123",
            token_type="bearer"
        )
        
        # Act & Assert
        user_json = user_response.model_dump()
        token_json = token.model_dump()
        
        assert "id" in user_json
        assert "email" in user_json
        assert "access_token" in token_json
        assert "token_type" in token_json