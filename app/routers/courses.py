from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models import Course, User
from app.schemas import CourseCreate, CourseResponse, CourseUpdate
from app.routers.auth import get_current_user

router = APIRouter(prefix="/courses", tags=["Courses"])

# 1. READ ALL (Public)
@router.get("/", response_model=list[CourseResponse])
async def get_courses(session: Session = Depends(get_session)):
    statement = select(Course)
    results = session.exec(statement).all()
    return results

# 2. CREATE (Protected & Stamped)
@router.post("/", response_model=CourseResponse, status_code=201)
async def create_course(
    course_data: CourseCreate, 
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    new_course = Course.model_validate(course_data)
    # Automatic Ownership Stamping
    new_course.user_id = current_user.id
    
    session.add(new_course)
    session.commit()
    session.refresh(new_course)
    return new_course

# 3. UPDATE (Protected & Ownership Check)
@router.patch("/{course_id}", response_model=CourseResponse)
async def update_course(
    course_id: int, 
    course_update: CourseUpdate, 
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    course_db = session.get(Course, course_id)
    if not course_db:
        raise HTTPException(status_code=404, detail="Course not found")
    
    # --- OWNERSHIP CHECK ---
    if course_db.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this course")
    
    update_data = course_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(course_db, key, value)
    
    session.add(course_db)
    session.commit()
    session.refresh(course_db)
    return course_db

# 4. DELETE (Protected & Ownership Check)
@router.delete("/{course_id}", status_code=204)
async def delete_course(
    course_id: int, 
    session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)
):
    course_db = session.get(Course, course_id)
    if not course_db:
        raise HTTPException(status_code=404, detail="Course not found")
    
    # --- OWNERSHIP CHECK ---
    if course_db.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this course")
    
    session.delete(course_db)
    session.commit()
    return None