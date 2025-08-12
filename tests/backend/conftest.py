"""
Backend-specific test fixtures and configuration.
"""
import pytest
from faker import Faker
from factory import Factory, Faker as FactoryFaker, Sequence

from users.models import User
from users.schemas import UserCreate

fake = Faker()


class UserFactory(Factory):
    """Factory for creating test User instances."""
    
    class Meta:
        model = UserCreate
    
    email = FactoryFaker('email')
    username = Sequence(lambda n: f"testuser{n}")
    password = FactoryFaker('password', length=12)


@pytest.fixture
def user_factory():
    """Provide UserFactory for tests."""
    return UserFactory


@pytest.fixture
def sample_user_data():
    """Provide sample user data for testing."""
    import uuid
    unique_id = str(uuid.uuid4())[:8]
    return {
        "email": f"test-{unique_id}@example.com",
        "username": f"testuser-{unique_id}",
        "password": "testpassword123"
    }


@pytest.fixture
def sample_user_create(sample_user_data):
    """Provide a UserCreate instance for testing."""
    return UserCreate(**sample_user_data)


@pytest.fixture
def created_user(db_session, sample_user_create):
    """Create and return a user in the database."""
    from users.service import UserService
    return UserService.create_user(db_session, sample_user_create)


@pytest.fixture
def multiple_users(db_session, user_factory):
    """Create multiple users in the database."""
    from users.service import UserService
    users = []
    for i in range(3):
        user_data = user_factory.build()
        created_user = UserService.create_user(db_session, user_data)
        users.append(created_user)
    return users