"""REST endpoints for faculty management."""
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from app.services import get_services
from database.repository import DuplicateRecordError


class FacultyCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=16, le=80)
    email: str = Field(min_length=3, max_length=150)
    department: str = Field(min_length=1, max_length=100)


class FacultyUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    age: int | None = Field(default=None, ge=16, le=80)
    email: str | None = Field(default=None, min_length=3, max_length=150)
    department: str | None = Field(default=None, min_length=1, max_length=100)


router = APIRouter(prefix="/faculty", tags=["Faculty"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_faculty(payload: FacultyCreate, services=Depends(get_services)):
    try:
        return services["faculty"].add_faculty(**payload.model_dump()).to_dict()
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_faculty(services=Depends(get_services)):
    return [item.to_dict() for item in services["faculty"].list_faculty()]


@router.get("/{faculty_id}")
def get_faculty(faculty_id: str, services=Depends(get_services)):
    try:
        item = services["faculty"].get_faculty(faculty_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Faculty not found")
    return item.to_dict()


@router.put("/{faculty_id}")
def update_faculty(faculty_id: str, payload: FacultyUpdate, services=Depends(get_services)):
    try:
        item = services["faculty"].update_faculty(
            faculty_id, **payload.model_dump(exclude_unset=True)
        )
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Faculty not found")
    return item.to_dict()


@router.delete("/{faculty_id}")
def delete_faculty(faculty_id: str, services=Depends(get_services)):
    try:
        deleted = services["faculty"].remove_faculty(faculty_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not deleted:
        raise HTTPException(status_code=404, detail="Faculty not found")
    return {"message": "Faculty deleted successfully"}
