"""
Unit tests for authentication utilities.
"""
import pytest
from datetime import datetime, timedelta
from fastapi import HTTPException
from jose import jwt

from users.auth import (
    verify_password,
    get_password_hash,
    create_access_token,
    verify_token,
    get_current_user,
    SECRET_KEY,
    ALGORITHM
)
from users.schemas import TokenData


class TestPasswordHashing:
    """Test password hashing and verification."""
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_password_hashing(self):
        """Test password hashing creates different hashes for same password."""
        password = "testpassword123"
        
        # Act
        hash1 = get_password_hash(password)
        hash2 = get_password_hash(password)
        
        # Assert
        assert hash1 != hash2  # Different salts should create different hashes
        assert hash1.startswith("$2b$")  # bcrypt format
        assert hash2.startswith("$2b$")  # bcrypt format
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_password_verification_success(self):
        """Test successful password verification."""
        password = "testpassword123"
        hashed = get_password_hash(password)
        
        # Act
        result = verify_password(password, hashed)
        
        # Assert
        assert result is True
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_password_verification_failure(self):
        """Test failed password verification."""
        password = "testpassword123"
        wrong_password = "wrongpassword"
        hashed = get_password_hash(password)
        
        # Act
        result = verify_password(wrong_password, hashed)
        
        # Assert
        assert result is False
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_empty_password_hashing(self):
        """Test hashing empty password."""
        password = ""
        
        # Act
        hashed = get_password_hash(password)
        
        # Assert
        assert hashed is not None
        assert len(hashed) > 0
        assert verify_password(password, hashed) is True


class TestJWTTokens:
    """Test JWT token creation and verification."""
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_create_access_token_default_expiry(self):
        """Test creating access token with default expiry."""
        data = {"sub": "test@example.com"}
        
        # Act
        token = create_access_token(data)
        
        # Assert
        assert token is not None
        assert len(token) > 0
        
        # Decode and verify
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        assert payload["sub"] == "test@example.com"
        assert "exp" in payload
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_create_access_token_custom_expiry(self):
        """Test creating access token with custom expiry."""
        data = {"sub": "test@example.com"}
        expires_delta = timedelta(minutes=60)
        
        # Act
        token = create_access_token(data, expires_delta)
        
        # Assert
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # Check that expiry is approximately 60 minutes from now
        exp_timestamp = payload["exp"]
        exp_datetime = datetime.utcfromtimestamp(exp_timestamp)
        expected_exp = datetime.utcnow() + expires_delta
        
        # Allow 1 minute tolerance for test execution time
        time_diff = abs((exp_datetime - expected_exp).total_seconds())
        assert time_diff < 60
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_verify_token_success(self):
        """Test successful token verification."""
        data = {"sub": "test@example.com"}
        token = create_access_token(data)
        credentials_exception = HTTPException(status_code=401, detail="Test")
        
        # Act
        result = verify_token(token, credentials_exception)
        
        # Assert
        assert isinstance(result, TokenData)
        assert result.email == "test@example.com"
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_verify_token_invalid_token(self):
        """Test verification of invalid token."""
        invalid_token = "invalid.token.here"
        credentials_exception = HTTPException(status_code=401, detail="Test")
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            verify_token(invalid_token, credentials_exception)
        
        assert exc_info.value.status_code == 401
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_verify_token_no_subject(self):
        """Test verification of token without subject."""
        # Create token without 'sub' claim
        data = {"other": "data"}
        token = create_access_token(data)
        credentials_exception = HTTPException(status_code=401, detail="Test")
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            verify_token(token, credentials_exception)
        
        assert exc_info.value.status_code == 401
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_verify_expired_token(self):
        """Test verification of expired token."""
        data = {"sub": "test@example.com"}
        # Create token that expires in the past
        expires_delta = timedelta(seconds=-60)
        token = create_access_token(data, expires_delta)
        credentials_exception = HTTPException(status_code=401, detail="Test")
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            verify_token(token, credentials_exception)
        
        assert exc_info.value.status_code == 401


class TestCurrentUserDependency:
    """Test get_current_user dependency."""
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_get_current_user_success(self, db_session, created_user):
        """Test successful current user retrieval."""
        # Arrange
        data = {"sub": created_user.email}
        token = create_access_token(data)
        
        # Act
        result = get_current_user(token, db_session)
        
        # Assert
        assert result is not None
        assert result.email == created_user.email
        assert result.username == created_user.username
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_get_current_user_invalid_token(self, db_session):
        """Test current user retrieval with invalid token."""
        invalid_token = "invalid.token.here"
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            get_current_user(invalid_token, db_session)
        
        assert exc_info.value.status_code == 401
        assert "Could not validate credentials" in str(exc_info.value.detail)
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_get_current_user_nonexistent_user(self, db_session):
        """Test current user retrieval for non-existent user."""
        # Arrange
        data = {"sub": "nonexistent@example.com"}
        token = create_access_token(data)
        
        # Act & Assert
        with pytest.raises(HTTPException) as exc_info:
            get_current_user(token, db_session)
        
        assert exc_info.value.status_code == 401
        assert "Could not validate credentials" in str(exc_info.value.detail)


class TestAuthConfiguration:
    """Test authentication configuration."""
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_secret_key_configuration(self):
        """Test that secret key is properly configured."""
        assert SECRET_KEY is not None
        assert len(SECRET_KEY) > 0
        assert SECRET_KEY != "your-secret-key-here-change-in-production"  # Should be overridden in tests
    
    @pytest.mark.unit
    @pytest.mark.auth
    def test_algorithm_configuration(self):
        """Test that algorithm is properly configured."""
        assert ALGORITHM == "HS256"