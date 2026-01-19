from contextlib import asynccontextmanager
from fastapi import FastAPI
from .database import create_db_and_tables
# Import both routers
from .routers import courses, auth

# 1. LIFESPAN (Runs on startup)
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

# 2. CREATE THE APP (Must be done before including routers!)
app = FastAPI(
    lifespan=lifespan,
    title="EduCore LMS",
    description="A professional Learning Management System API",
    version="0.1.0"
)

# 3. INCLUDE ROUTERS (Now 'app' exists, so this works)
app.include_router(courses.router)
app.include_router(auth.router)

# 4. ROOT ENDPOINT
@app.get("/")
async def health_check():
    return {"status": "active", "db": "connected"}