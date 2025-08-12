# Test Suite Documentation

This directory contains comprehensive tests for the JMCB User Management application.

## Test Structure

```
tests/
├── __init__.py                  # Test package
├── conftest.py                  # Global test configuration
├── pytest.ini                  # Pytest configuration (at project root)
├── backend/                     # Backend tests
│   ├── __init__.py
│   ├── conftest.py             # Backend-specific fixtures
│   └── users/                  # User module tests
│       ├── __init__.py
│       ├── test_user_service.py    # UserService unit tests
│       ├── test_auth.py           # Authentication utility tests
│       ├── test_schemas.py        # Schema validation tests
│       └── test_integration.py    # Integration tests
├── frontend/                    # Frontend tests (future)
└── README.md                   # This file
```

## Test Categories

### Unit Tests (`@pytest.mark.unit`)
- Test individual functions and methods in isolation
- Mock external dependencies
- Fast execution
- High coverage of edge cases

### Integration Tests (`@pytest.mark.integration`) 
- Test interaction between components
- Use real database (in-memory SQLite)
- Test complete workflows
- Verify data persistence

### Service Tests (`@pytest.mark.service`)
- Focus on business logic in service layer
- Test UserService methods
- Validate business rules

### Authentication Tests (`@pytest.mark.auth`)
- Test password hashing and verification
- JWT token creation and validation
- User authentication flows

## Running Tests

### Prerequisites

Install test dependencies:
```bash
# Using uv (recommended)
cd backend
uv pip install -e ".[test]"

# Using pip
pip install -e ".[test]"
```

### Basic Test Execution

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test categories
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m auth          # Authentication tests only
pytest -m service       # Service layer tests only

# Run tests for specific module
pytest tests/backend/users/test_user_service.py
pytest tests/backend/users/test_auth.py

# Run specific test
pytest tests/backend/users/test_user_service.py::TestUserServiceRegistration::test_create_user_success
```

### Test Coverage

```bash
# Run tests with coverage report
pytest --cov=backend --cov-report=html

# Generate coverage report
pytest --cov=backend --cov-report=term-missing

# Coverage for specific module
pytest --cov=backend.users --cov-report=html tests/backend/users/
```

### Advanced Test Options

```bash
# Run tests in parallel (requires pytest-xdist)
pytest -n auto

# Stop on first failure
pytest -x

# Show local variables on failure
pytest -l

# Run only failed tests from last run
pytest --lf

# Disable warnings
pytest --disable-warnings

# Run slow tests only
pytest -m slow
```

## Test Files Overview

### `test_user_service.py`
Comprehensive tests for the UserService class:

- **TestUserServiceRegistration**: User creation, duplicate handling
- **TestUserServiceQueries**: Database query methods
- **TestUserServiceAuthentication**: User login and authentication
- **TestUserServiceProfile**: User profile management
- **TestUserServiceTokenGeneration**: JWT token creation
- **TestUserServiceAdminMethods**: Admin-specific service methods

Key test scenarios:
- Successful user registration
- Duplicate email/username validation
- Password hashing verification
- User authentication flows
- Token generation and validation

### `test_auth.py`
Authentication utility tests:

- **TestPasswordHashing**: Password hashing and verification
- **TestJWTTokens**: JWT token creation and validation  
- **TestCurrentUserDependency**: Current user dependency testing
- **TestAuthConfiguration**: Authentication configuration validation

Key test scenarios:
- Password hashing uniqueness and verification
- JWT token creation with custom expiry
- Token verification and validation
- Invalid token handling
- Current user retrieval

### `test_schemas.py`
Pydantic schema validation tests:

- **TestUserBaseSchema**: Base user schema validation
- **TestUserCreateSchema**: User creation schema validation
- **TestUserResponseSchema**: API response schema validation
- **TestUserLoginSchema**: Login schema validation
- **TestTokenSchema**: Token schema validation
- **TestTokenDataSchema**: Token data schema validation

Key test scenarios:
- Valid data validation
- Required field validation
- Type validation
- Schema inheritance
- JSON serialization

### `test_integration.py`
Integration tests for component interaction:

- **TestUserRegistrationToLogin**: Complete registration to login flow
- **TestAuthenticationFlow**: Token creation and verification flow
- **TestUserServiceWithDatabase**: Database persistence testing
- **TestConcurrentOperations**: Multiple user operations
- **TestErrorHandlingIntegration**: Error handling across components

Key test scenarios:
- End-to-end user workflows
- Database persistence verification
- Token lifecycle management
- Concurrent user operations
- Cross-component error handling

### `test_admin_router.py`
Unit tests for admin router endpoints:

- **TestAdminRouter**: Admin endpoint functionality
- **TestAdminRoleBasedAccessControl**: Role-based security testing

Key admin router scenarios:
- Admin user listing and management
- Role updates and user deletion
- Access control enforcement
- Error handling for edge cases

### `test_admin_integration.py`
Integration tests for admin API workflows:

- **TestAdminIntegration**: End-to-end admin operations
- **TestAdminWorkflows**: Complete admin user management

Key admin integration scenarios:
- Complete user management lifecycle
- Role promotion/demotion workflows
- Security boundary enforcement
- Multi-user admin operations

## Test Fixtures

### Global Fixtures (`tests/conftest.py`)
- `test_engine`: In-memory SQLite database engine
- `test_session`: Database session with automatic cleanup
- `db_session`: Alias for test_session
- `setup_test_environment`: Test environment variables

### Backend Fixtures (`tests/backend/conftest.py`)
- `user_factory`: Factory for generating test users
- `sample_user_data`: Static test user data
- `sample_user_create`: UserCreate instance for testing
- `created_user`: Pre-created user in database
- `multiple_users`: Multiple test users

## Test Data Management

### Factory Boy Integration
Uses Factory Boy for generating realistic test data:

```python
# Generate random user data
user_data = user_factory.build()

# Create multiple users
users = user_factory.build_batch(5)
```

### Static Test Data
Predefined test data for consistent testing:

```python
sample_user_data = {
    "email": "test@example.com",
    "username": "testuser", 
    "password": "testpassword123"
}
```

## Database Testing

### In-Memory Database
- Uses SQLite in-memory database for fast tests
- Automatic table creation and cleanup
- Isolated test sessions

### Transaction Management
- Each test runs in isolated transaction
- Automatic rollback after each test
- Clean database state for every test

## Best Practices

### Writing Tests

1. **Arrange-Act-Assert Pattern**
   ```python
   def test_example(self, db_session):
       # Arrange
       user_data = UserCreate(email="test@example.com", ...)
       
       # Act
       result = UserService.create_user(db_session, user_data)
       
       # Assert
       assert result.email == "test@example.com"
   ```

2. **Descriptive Test Names**
   - Use `test_method_scenario_expected_outcome` format
   - Example: `test_create_user_duplicate_email_raises_exception`

3. **Test One Thing**
   - Each test should verify one specific behavior
   - Use multiple tests for different scenarios

4. **Use Fixtures**
   - Leverage fixtures for setup and teardown
   - Share common test data via fixtures

### Test Organization

1. **Group Related Tests**
   - Use test classes to group related functionality
   - Example: `TestUserServiceRegistration`

2. **Mark Tests Appropriately**
   - Use pytest marks: `@pytest.mark.unit`, `@pytest.mark.integration`
   - Add custom marks for specific features

3. **Test Error Cases**
   - Test both success and failure scenarios
   - Verify proper error messages and status codes

## Continuous Integration

### GitHub Actions (Future)
Example configuration for automated testing:

```yaml
name: Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.9
      - name: Install dependencies
        run: |
          cd backend
          pip install uv
          uv pip install -e ".[test]"
      - name: Run tests
        run: pytest --cov=backend --cov-report=xml
```

## Performance Testing

### Test Execution Speed
- Unit tests: < 1ms per test
- Integration tests: < 100ms per test
- Full suite: < 30 seconds

### Optimization Tips
- Use in-memory database for speed
- Mock external dependencies in unit tests
- Run tests in parallel when possible

## Troubleshooting

### Common Issues

1. **Import Errors**
   - Ensure backend directory is in Python path
   - Check `conftest.py` path configuration

2. **Database Errors**
   - Verify SQLite is available
   - Check table creation in fixtures

3. **Token Errors**
   - Verify test environment variables
   - Check SECRET_KEY configuration

4. **Fixture Errors**
   - Ensure fixtures are properly scoped
   - Check fixture dependencies

### Debug Mode
```bash
# Run with debugging
pytest --pdb

# Capture print statements
pytest -s

# Show fixture setup
pytest --setup-show
```

## Future Enhancements

- Add API endpoint tests (FastAPI TestClient)
- Add frontend JavaScript tests
- Add performance benchmarking
- Add mutation testing
- Add property-based testing
- Add visual regression tests