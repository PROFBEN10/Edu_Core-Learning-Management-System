from datetime import datetime, timedelta
from passlib.context import CryptContext
from jose import jwt

# 1. CONFIGURATION
# In a real job, these go in a .env file. For now, we keep them here.
SECRET_KEY = "super-secret-key-change-this-in-production" 
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# 2. PASSWORD HASHING (Same as before)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# 3. TOKEN GENERATION (The New Part)
def create_access_token(data: dict):
    """
    Creates a JWT token that expires in 30 minutes.
    """
    to_encode = data.copy()
    
    # Set expiration time
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    # Create the token using our SECRET_KEY
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt