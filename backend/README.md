# FastAPI Backend with uv

This backend uses [uv](https://github.com/astral-sh/uv) for fast Python package management.

## Quick Start

1. Install uv (if not already installed):
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

2. Create virtual environment and install dependencies:
   ```bash
   uv venv
   uv pip install -e .
   ```

3. Create `.env` file:
   ```bash
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   DATABASE_URL=sqlite:///./users.db
   ```

4. Run the server:
   ```bash
   uv run python main.py
   ```

## Benefits of uv

- **10-100x faster** than pip for dependency resolution
- **Drop-in replacement** for pip commands
- **Better dependency resolution** and conflict detection
- **Faster virtual environment creation**

## Available Commands

```bash
# Install dependencies
uv pip install -e .

# Add a new dependency
uv add package-name

# Remove a dependency
uv remove package-name

# Run commands in the virtual environment
uv run python main.py
uv run pytest

# Sync dependencies (install exactly what's in pyproject.toml)
uv pip sync
```

## Migration from pip

The project has been migrated from `requirements.txt` to `pyproject.toml` for better dependency management with uv. The old `requirements.txt` is kept for reference but uv will use `pyproject.toml`.

## Development

For development dependencies:
```bash
uv pip install -e ".[dev]"
```

This includes testing tools like pytest.