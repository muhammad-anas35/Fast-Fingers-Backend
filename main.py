from datetime import timedelta
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.security import OAuth2PasswordRequestForm
from typing import Optional
from models import UserCreate, UserInDB, Token
from security import (
    get_password_hash,
    authenticate_user,
    create_access_token,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    get_current_user
)
from database import fake_users_db


app = FastAPI(title="User Authentication API", version="1.0.0")


@app.post("/sign_up", response_model=Token, status_code=status.HTTP_201_CREATED)
async def sign_up(user: UserCreate):
    """
    Register a new user with full name, email and password.
    Returns an access token upon successful registration.
    """
    # Check if user already exists (using email as unique identifier)
    if user.email in fake_users_db:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )
    
    # Hash the password
    hashed_password = get_password_hash(user.password)
    
    # Generate a unique ID for the user
    user_id = len(fake_users_db) + 1
    
    # Create new user with hashed password
    new_user = UserInDB(
        id=user_id,
        full_name=user.full_name,
        email=user.email,
        hashed_password=hashed_password
    )
    
    # Add user to database (using email as key)
    fake_users_db[user.email] = new_user.model_dump()
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/sign_in", response_model=Token)
async def sign_in(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Login endpoint that accepts email and password.
    Returns an access token upon successful authentication.
    """
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/users/me", response_model=UserInDB)
async def read_users_me(current_user: UserInDB = Depends(get_current_user)):
    """
    Get current user's information.
    Requires a valid access token.
    """
    return current_user