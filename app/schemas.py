from pydantic import BaseModel

# 1. Base Schema (Shared properties)
class CourseBase(BaseModel):
    title: str
    description: str | None = None
    instructor: str

# 2. Create Schema (Input)
class CourseCreate(CourseBase):
    price: float

# 3. Response Schema (Output)
# REPAIR: The Config MUST be here!
class CourseResponse(CourseBase):
    id: int
    price: float
    
    class Config:
        from_attributes = True

# 4. Update Schema (Input)
class CourseUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    instructor: str | None = None
    price: float | None = None


    # ... (Course schemas are above) ...

# 5. User Registration (Input)
class UserCreate(BaseModel):
    username: str
    email: str | None = None
    password: str  # The raw password (e.g., "secret123")

# 6. User Response (Output)
# Notice we DO NOT include the password here. Security risk!
class UserResponse(BaseModel):
    id: int
    username: str
    email: str | None = None
    
    class Config:
        from_attributes = True
        

        # ... (UserResponse is above) ...

# 7. Token Response
class Token(BaseModel):
    access_token: str
    token_type: str