from sqlmodel import SQLModel, Field, Relationship

# 1. THE USER TABLE
class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    email: str | None = None
    hashed_password: str

# 2. THE COURSE TABLE
class Course(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    
    title: str
    description: str | None = None
    instructor: str
    price: float
    
    # --- NEW: The Owner Stamp ---
    # This stores the ID of the user who created this course.
    # foreign_key="user.id" links it directly to the User table.
    user_id: int | None = Field(default=None, foreign_key="user.id")