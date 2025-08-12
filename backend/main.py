from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

from database import engine
from users.models import Base
from users import users_router, auth_router, admin_router
from games import games_router

load_dotenv()

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="JMCB Bridge Application API",
    description="A comprehensive API for bridge games and user management built with FastAPI",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080"],  # Vue.js dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(users_router)
app.include_router(auth_router)
app.include_router(admin_router)
app.include_router(games_router)

# Legacy endpoints for backward compatibility with existing frontend
from fastapi import Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import get_db
from users import UserCreate, UserResponse, Token, UserService, get_current_user, User

@app.post("/register", response_model=UserResponse)
def register_user_legacy(user_create: UserCreate, db: Session = Depends(get_db)):
    """Legacy endpoint - use /users/register instead"""
    return UserService.create_user(db, user_create)

@app.post("/token", response_model=Token)
def login_legacy(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Legacy endpoint - use /auth/token instead"""
    return UserService.login_user(db, form_data.username, form_data.password)

@app.get("/users/me", response_model=UserResponse)
def get_current_user_legacy(current_user: User = Depends(get_current_user)):
    """Legacy endpoint - use /users/me instead"""
    return UserService.get_user_profile(current_user)

@app.get("/")
def read_root():
    return {"message": "User Authentication API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)