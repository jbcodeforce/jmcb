from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from database import get_db
from users.schemas import Token
from users.service import UserService

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """
    OAuth2 compatible token login endpoint.
    
    This endpoint is used by the frontend to get access tokens.
    - **username**: User's email address (OAuth2 spec uses 'username' field)
    - **password**: User's password
    """
    return UserService.login_user(db, form_data.username, form_data.password)