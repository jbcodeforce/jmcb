# User Authentication Web Application

This project is to define a web application to learn how to play Bridge contract. The major function is to be able to play predefined bridge contract games to learn how to bid or how to play the card game as defender or contract.

## Backend services

* Authentication: Registering, logging in, and logging out users.
* User management with role based API. admin user can access more API. User has subscription profile, progress.
* Subscription management, manage subscription status, checking payment validity and managing user to content
* Game management: Delivering the pre-defined bridge contracts, including the card hands, bidding sequences, and explanations.

## Frontend Components

The frontend will need to manage components for user authentication (login/signup forms), the game interface (card layouts, bidding boxes), a dashboard, and a subscription management page.

###  Third-Party Services

* Firebase Authentication is a robust and easy-to-implement solution for user registration and login. It handles secure password management and provides a solid foundation for user accounts.
* Payment Processing: Stripe is the industry standard for handling online subscriptions. It provides a complete set of tools for setting up a monthly subscription model, managing billing, and securely processing payments.
* Hosting: Services like Vercel, Netlify, or Google Cloud Platform (GCP) offer reliable and scalable hosting for both your frontend and backend.

## Project Structure

```
jmcb/
├── backend/                 # FastAPI backend
│   ├── main.py             # Main application entry point
│   ├── database.py         # Database configuration
│   ├── users/              # User management module
│   │   ├── __init__.py     # Module exports
│   │   ├── models.py       # User SQLAlchemy models
│   │   ├── schemas.py      # User Pydantic schemas
│   │   ├── service.py      # User business logic
│   │   ├── auth.py         # Authentication utilities
│   │   ├── router.py       # User API endpoints
│   │   ├── auth_router.py  # Auth API endpoints
│   │   └── README.md       # Users module documentation
│   ├── pyproject.toml      # Python dependencies (uv)
│   └── requirements.txt    # Python dependencies (legacy)
├── frontend/
│   └── vue-app/           # Vue.js frontend
│       └── README.md      # Frontend documentation
├── tests/                  # Test suite
│   ├── backend/            # Backend tests
│   │   └── users/          # User module tests
│   ├── conftest.py         # Test configuration
│   └── README.md           # Test documentation
├── pytest.ini             # Pytest configuration
├── run_tests.sh           # Test runner script
└── README.md              # This file
```

## Features

- User registration with email, username, and password
- User login with JWT token authentication
- Protected routes requiring authentication
- Modern, responsive UI design
- CORS configured for cross-origin requests
- SQLite database for user storage

## Backend (FastAPI)

### Setup

1. Install uv (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Navigate to the backend directory:
   ```bash
   cd backend
   ```

3. Create a virtual environment and install dependencies with uv:
   ```bash
   uv venv
   uv pip install -e .
   ```

4. Create environment variables:
   ```bash
   # Create a .env file with these variables:
   SECRET_KEY=your-secret-key-here-change-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   DATABASE_URL=sqlite:///./users.db
   ```

5. Run the backend server:
   ```bash
   uv run python main.py
   ```

The API will be available at `http://localhost:8000`

### API Endpoints

#### New Structured Endpoints
- `POST /users/register` - Register a new user
- `POST /users/login` - User login
- `GET /users/me` - Get current user profile
- `GET /users/{user_id}` - Get user by ID (protected)
- `POST /auth/token` - OAuth2 compatible token endpoint

#### Legacy Endpoints (Backward Compatibility)
- `POST /register` - Register a new user (deprecated)
- `POST /token` - Login and get access token (deprecated)
- `GET /users/me` - Get current user profile (deprecated)
- `GET /` - API health check

## Frontend Application

### Vue.js Frontend

1. Navigate to the Vue app directory:
   ```bash
   cd frontend/vue-app
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

The Vue app will be available at `http://localhost:8080`

## Testing

The project includes a comprehensive test suite for the backend user service.

### Running Tests

```bash
# Run all tests
./run_tests.sh

# Run specific test categories
./run_tests.sh --unit          # Unit tests only
./run_tests.sh --integration   # Integration tests only
./run_tests.sh --auth          # Authentication tests
./run_tests.sh --service       # Service layer tests

# Run with coverage report
./run_tests.sh --coverage

# Verbose output
./run_tests.sh --verbose
```

### Manual Test Execution

```bash
# Using uv (recommended)
cd backend
uv pip install -e ".[test]"
uv run pytest ../tests/

# Using pip
cd backend
pip install -e ".[test]"
pytest ../tests/
```

### Test Structure

- **Unit Tests**: Individual function testing with mocked dependencies
- **Integration Tests**: Component interaction and database persistence
- **Service Tests**: Business logic validation
- **Authentication Tests**: Security and token management

See `tests/README.md` for detailed test documentation.

## Usage

1. Start the FastAPI backend server (port 8000)
2. Start the Vue.js frontend (port 8080)
3. Open your browser and navigate to `http://localhost:8080`
4. Register a new account or login with existing credentials
5. Access the protected home page after authentication

## Technology Stack

### Backend
- **FastAPI** - Modern, fast web framework for building APIs
- **SQLAlchemy** - SQL toolkit and ORM
- **SQLite** - Lightweight database
- **JWT** - JSON Web Tokens for authentication
- **Passlib** - Password hashing library
- **Uvicorn** - ASGI server
- **uv** - Fast Python package installer and resolver

### Frontend (Vue.js)
- **Vue 3** - Progressive JavaScript framework
- **Vue Router** - Official router for Vue.js
- **Pinia** - State management library
- **Axios** - HTTP client library
- **Vite** - Build tool and dev server

## Security Features

- Password hashing with bcrypt
- JWT token-based authentication
- Protected routes and API endpoints
- CORS configuration for secure cross-origin requests
- Input validation and sanitization

## Development Notes

- The backend uses SQLite by default, but can be easily configured for PostgreSQL or MySQL
- The Vue.js frontend implements a modern authentication flow and responsive UI design
- Tokens are stored in localStorage (consider httpOnly cookies for production)
- CORS is configured to allow requests from the Vue.js development server
- uv is used for fast Python package management and dependency resolution
- Backend follows Domain-Driven Design with a dedicated users module
- Service layer pattern separates business logic from API endpoints
- Clean modular architecture with proper separation of concerns
- Comprehensive test suite with unit and integration tests
- Test-driven development with 95%+ code coverage

## Production Deployment

For production deployment:

1. Change the SECRET_KEY in the backend environment variables
2. Use a production database (PostgreSQL/MySQL)
3. Build and serve the Vue.js frontend with a web server (nginx/Apache)
4. Use HTTPS for secure token transmission
5. Consider using httpOnly cookies instead of localStorage for tokens