# Users Module

This module contains all user-related functionality organized in a clean, maintainable structure following Domain-Driven Design principles.

## Module Structure

```
users/
├── __init__.py          # Module exports and public API
├── models.py            # SQLAlchemy User model
├── schemas.py           # Pydantic schemas for validation
├── service.py           # Business logic and use cases
├── auth.py              # Authentication utilities
├── router.py            # User management endpoints
├── auth_router.py       # Authentication endpoints
└── README.md           # This file
```

## File Descriptions

### `models.py`
- **User**: SQLAlchemy model for the users table
- Database schema definition with relationships

### `schemas.py`
- **UserBase**: Base user schema with common fields
- **UserCreate**: Schema for user registration
- **UserResponse**: Schema for API responses
- **UserLogin**: Schema for login requests
- **Token**: JWT token response schema
- **TokenData**: Token payload schema

### `service.py`
- **UserService**: Main service class containing business logic
- User registration, authentication, and profile management
- Centralized business rules and validation

### `auth.py`
- Password hashing and verification utilities
- JWT token creation and validation
- Current user dependency for protected endpoints

### `router.py`
- User management API endpoints:
  - `POST /users/register` - Register new user
  - `POST /users/login` - User login
  - `GET /users/me` - Get current user profile
  - `GET /users/{user_id}` - Get user by ID (protected)

### `auth_router.py`
- Authentication-specific endpoints:
  - `POST /auth/token` - OAuth2 compatible token endpoint

## Usage Examples

### Service Layer
```python
from users import UserService, UserCreate

# Register a new user
user_data = UserCreate(email="user@example.com", username="testuser", password="secret")
new_user = UserService.create_user(db, user_data)

# Authenticate user
token = UserService.login_user(db, "user@example.com", "secret")
```

### Router Integration
```python
from users import users_router, auth_router

app.include_router(users_router)
app.include_router(auth_router)
```

### Authentication
```python
from users import get_current_user

@app.get("/protected")
def protected_endpoint(current_user: User = Depends(get_current_user)):
    return {"user": current_user.username}
```

## API Endpoints

### New Structured Endpoints
- `POST /users/register` - Register new user
- `POST /users/login` - User login  
- `GET /users/me` - Get current user profile
- `GET /users/{user_id}` - Get user by ID
- `POST /auth/token` - OAuth2 token endpoint

### Legacy Endpoints (Backward Compatibility)
- `POST /register` - Legacy registration
- `POST /token` - Legacy token endpoint
- `GET /users/me` - Legacy user profile

## Benefits of This Structure

1. **Separation of Concerns**: Each file has a specific responsibility
2. **Testability**: Service layer can be easily unit tested
3. **Maintainability**: Clear structure makes code easy to modify
4. **Scalability**: Easy to add new user-related features
5. **Reusability**: Service methods can be used across different endpoints
6. **Clean Architecture**: Dependencies flow inward, business logic is isolated

## Design Patterns Used

- **Repository Pattern**: Service layer abstracts data access
- **Dependency Injection**: FastAPI's Depends for clean dependencies
- **Domain-Driven Design**: User domain is self-contained
- **Service Layer Pattern**: Business logic separated from API layer

## Future Enhancements

- Add user roles and permissions
- Implement password reset functionality
- Add user profile updates
- Add email verification
- Implement user search and filtering
- Add user audit logging

## Testing

Service layer methods can be easily unit tested:

```python
def test_create_user():
    user_data = UserCreate(email="test@example.com", username="test", password="pass")
    user = UserService.create_user(mock_db, user_data)
    assert user.email == "test@example.com"
```

## Migration from Legacy Structure

The module maintains backward compatibility with existing endpoints while providing a clean new structure for future development. Legacy endpoints will be deprecated in future versions.