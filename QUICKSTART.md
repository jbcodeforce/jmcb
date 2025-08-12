# Quick Start Guide

Follow these steps to get the application running quickly:

## 1. Start the Backend (Required)

```bash
# Option A: Use the startup script
./start_backend.sh

# Option B: Manual setup
cd backend
# Install uv if not already installed
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv
uv pip install -e .
# Create .env file with required variables (see README.md)
uv run python main.py
```

The backend will be running on `http://localhost:8000`

## 2. Start the Vue.js Frontend

```bash
cd frontend/vue-app
npm install
npm run dev
```

Access at: `http://localhost:8080`

## 3. Test the Application

1. Open your browser to the frontend URL
2. Click "Register" to create a new account
3. Fill in email, username, and password
4. Click "Login" to sign in
5. You should see the welcome page with your user information

## API Testing

You can also test the API directly:

```bash
# Register a user
curl -X POST "http://localhost:8000/register" \
     -H "Content-Type: application/json" \
     -d '{"email": "test@example.com", "username": "testuser", "password": "testpass123"}'

# Login
curl -X POST "http://localhost:8000/token" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=test@example.com&password=testpass123"
```

## Troubleshooting

- **Backend not starting**: Make sure Python 3.8+ and uv are installed
- **uv not found**: Install uv with `curl -LsSf https://astral.sh/uv/install.sh | sh`
- **Frontend not starting**: Make sure Node.js and npm are installed
- **CORS errors**: Ensure the backend is running on port 8000
- **Database errors**: The SQLite database will be created automatically

## Next Steps

- Check the full README.md for detailed documentation
- Explore the code structure in each application
- Customize the UI and add new features