from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlmodel import Session, select

# Internal imports
from app.database import get_session
from app.models import User
from app.schemas import UserCreate, UserResponse, Token
from app.utils import (
    hash_password, 
    verify_password, 
    create_access_token, 
    SECRET_KEY, 
    ALGORITHM
)

router = APIRouter(tags=["Authentication"])

# This tells FastAPI: "Look for the token in the Authorization header"
# tokenUrl="login" refers to the function name or path of our login endpoint
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

# --- 1. REGISTER ENDPOINT ---
@router.post("/register", response_model=UserResponse, status_code=201)
async def register_user(user_data: UserCreate, session: Session = Depends(get_session)):
    # Check if username exists
    statement = select(User).where(User.username == user_data.username)
    existing_user = session.exec(statement).first()
    
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already taken")
    
    # Hash password and save
    hashed_pwd = hash_password(user_data.password)
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_pwd
    )
    
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

# --- 2. LOGIN ENDPOINT ---
@router.post("/login", response_model=Token)
async def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    # Find user
    statement = select(User).where(User.username == form_data.username)
    user = session.exec(statement).first()
    
    # Verify password
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create Token
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# --- 3. THE SECURITY GUARD (Dependency) ---
# This function is used by OTHER routers to protect their endpoints.
async def get_current_user(token: str = Depends(oauth2_scheme), session: Session = Depends(get_session)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode the Token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
        
    # Check if user actually exists in DB
    statement = select(User).where(User.username == username)
    user = session.exec(statement).first()
    
    if user is None:
        raise credentials_exception
        
    return user