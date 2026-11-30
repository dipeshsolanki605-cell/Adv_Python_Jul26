"""REST endpoints for student management."""
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from app.services import get_services
from database.repository import DuplicateRecordError


class StudentCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=16, le=80)
    email: str = Field(min_length=3, max_length=150)
    department: str = Field(min_length=1, max_length=100)


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    age: int | None = Field(default=None, ge=16, le=80)
    email: str | None = Field(default=None, min_length=3, max_length=150)
    department: str | None = Field(default=None, min_length=1, max_length=100)


router = APIRouter(prefix="/students", tags=["Students"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, services=Depends(get_services)):
    try:
        student = services["students"].add_student(**payload.model_dump())
        return student.to_dict()
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_students(services=Depends(get_services)):
    return [item.to_dict() for item in services["students"].list_students()]


@router.get("/{student_id}")
def get_student(student_id: str, services=Depends(get_services)):
    try:
        item = services["students"].get_student(student_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Student not found")
    return item.to_dict()


@router.put("/{student_id}")
def update_student(student_id: str, payload: StudentUpdate, services=Depends(get_services)):
    try:
        item = services["students"].update_student(
            student_id, **payload.model_dump(exclude_unset=True)
        )
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Student not found")
    return item.to_dict()


@router.delete("/{student_id}")
def delete_student(student_id: str, services=Depends(get_services)):
    try:
        deleted = services["students"].remove_student(student_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}
