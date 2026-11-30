"""REST endpoints for student enrollments."""
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.services import get_services
from database.repository import DuplicateRecordError


class EnrollmentCreate(BaseModel):
    student_id: str
    course_code: str


router = APIRouter(prefix="/enrollments", tags=["Enrollments"])


@router.post("", status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: EnrollmentCreate, services=Depends(get_services)):
    try:
        return services["enrollments"].enroll_student(**payload.model_dump()).to_dict()
    except (ValueError, DuplicateRecordError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.get("")
def list_enrollments(services=Depends(get_services)):
    return [item.to_dict() for item in services["enrollments"].list_enrollments()]


@router.delete("/{enrollment_id}")
def delete_enrollment(enrollment_id: str, services=Depends(get_services)):
    deleted = services["enrollments"].remove_enrollment(enrollment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return {"message": "Enrollment deleted successfully"}
