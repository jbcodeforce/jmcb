#!/bin/bash

# Start the FastAPI backend server
echo "Starting FastAPI backend server..."
echo "Make sure you have uv installed:"
echo "curl -LsSf https://astral.sh/uv/install.sh | sh"
echo ""

cd backend

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "uv is not installed. Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    source $HOME/.cargo/env
fi

# Create virtual environment with uv if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment with uv..."
    uv venv
fi

# Install dependencies with uv
echo "Installing/updating dependencies with uv..."
uv pip install -e .

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cat > .env << EOL
SECRET_KEY=your-secret-key-here-change-in-production-$(date +%s)
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
DATABASE_URL=sqlite:///./users.db
EOL
fi

echo "Starting FastAPI server on http://localhost:8000"
uv run python main.py