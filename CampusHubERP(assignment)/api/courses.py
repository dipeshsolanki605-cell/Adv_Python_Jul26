"""REST endpoints for course management."""
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from app.services import get_services
from database.repository import DuplicateRecordError


class CourseCreate(BaseModel):
    course_name: str = Field(min_length=1, max_length=150)
    credits: int = Field(gt=0)


class CourseUpdate(BaseModel):
    course_name: str | None = Field(default=None, min_length=1, max_length=150)
    credits: int | None = Field(default=None, gt=0)


router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_course(payload: CourseCreate, services=Depends(get_services)):
    try:
        return services["courses"].add_course(**payload.model_dump()).to_dict()
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_courses(services=Depends(get_services)):
    return [item.to_dict() for item in services["courses"].list_courses()]


@router.get("/{course_code}")
def get_course(course_code: str, services=Depends(get_services)):
    try:
        item = services["courses"].get_course(course_code)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Course not found")
    return item.to_dict()


@router.put("/{course_code}")
def update_course(course_code: str, payload: CourseUpdate, services=Depends(get_services)):
    try:
        item = services["courses"].update_course(
            course_code, **payload.model_dump(exclude_unset=True)
        )
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not item:
        raise HTTPException(status_code=404, detail="Course not found")
    return item.to_dict()


@router.delete("/{course_code}")
def delete_course(course_code: str, services=Depends(get_services)):
    try:
        deleted = services["courses"].remove_course(course_code)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if not deleted:
        raise HTTPException(status_code=404, detail="Course not found")
    return {"message": "Course deleted successfully"}
