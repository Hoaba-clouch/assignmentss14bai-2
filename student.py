from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from typing import List

from .. import schemas, services, database

router = APIRouter(
    prefix="/students",
    tags=["students"]
)

@router.get("/", response_model=List[schemas.StudentResponse])
def get_all_students(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """
    Retrieve a list of all students.
    """
    students = services.get_students(db, skip=skip, limit=limit)
    return students

@router.post("/", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_new_student(student: schemas.StudentCreate, db: Session = Depends(database.get_db)):
    """
    Create a new student record.
    """
    # Optional: Check if email already exists
    # db_student_by_email = db.query(database.models.Student).filter(database.models.Student.email == student.email).first()
    # if db_student_by_email:
    #     raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")
    
    return services.create_student(db=db, student=student)

@router.get("/{student_id}", response_model=schemas.StudentResponse)
def get_student_by_id(student_id: int, db: Session = Depends(database.get_db)):
    """
    Retrieve details of a single student by ID.
    """
    db_student = services.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return db_student

@router.put("/{student_id}", response_model=schemas.StudentResponse)
def update_existing_student(student_id: int, student: schemas.StudentUpdate, db: Session = Depends(database.get_db)):
    """
    Update an existing student's information by ID.
    """
    db_student = services.get_student(db, student_id=student_id)
    if db_student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    
    updated_student = services.update_student(db=db, student_id=student_id, student_update=student)
    return updated_student

@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_student(student_id: int, db: Session = Depends(database.get_db)):
    """
    Delete a student record by ID.
    """
    success = services.delete_student(db, student_id=student_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT) # Explicitly return a 204 response
