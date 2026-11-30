from fastapi.testclient import TestClient
import pytest

from app.core.validators import validate_email, validate_student_id
from app.models.student import Student
from app.services.student_service import StudentService
from app.services import get_services
from app.services.faculty_service import FacultyService
from app.services.course_service import CourseService
from app.services.enrollment_service import EnrollmentService
from main import app


def test_add_get_update_delete_student(repository):
    service = StudentService(repository)
    student = service.add_student("Riya Shah", 20, "riya@example.com", "Computer Science")
    assert student.student_id == "ST001"
    assert service.get_student("ST001").name == "Riya Shah"
    updated = service.update_student("ST001", name="Riya Patel")
    assert updated.name == "Riya Patel"
    assert service.remove_student("ST001") is True
    assert service.get_student("ST001") is None


def test_student_search_and_department_filter(repository):
    service = StudentService(repository)
    service.add_student("Aman Jain", 19, "aman@example.com", "IT")
    service.add_student("Zoya Khan", 21, "zoya@example.com", "Computer Science")
    assert service.list_names_uppercase() == ["AMAN JAIN", "ZOYA KHAN"]
    assert len(service.filter_by_department("IT")) == 1


def test_student_descriptors_and_timestamps():
    student = Student("ST001", "Nina", 20, "nina@example.com", "IT")
    assert student.created_at is not None
    assert student.updated_at is not None
    with pytest.raises(ValueError):
        Student("ST002", "", 20, "nina@example.com", "IT")
    with pytest.raises(ValueError):
        Student("ST003", "Nina", 15, "nina@example.com", "IT")


def test_student_regex_validation():
    assert validate_student_id("ST001") == "ST001"
    assert validate_email("test@example.com") == "test@example.com"
    with pytest.raises(ValueError):
        validate_student_id("ST1")
    with pytest.raises(ValueError):
        validate_email("wrong-email")


def test_student_api_create_and_get(repository):
    services = {
        "students": StudentService(repository),
        "faculty": FacultyService(repository),
        "courses": CourseService(repository),
        "enrollments": EnrollmentService(repository),
    }
    app.dependency_overrides[get_services] = lambda: services
    try:
        with TestClient(app) as client:
            response = client.post(
                "/students",
                json={
                    "name": "Test Student",
                    "age": 20,
                    "email": "test@example.com",
                    "department": "IT",
                },
            )
            assert response.status_code == 201
            assert response.json()["student_id"] == "ST001"
            assert client.get("/students/ST001").status_code == 200
    finally:
        app.dependency_overrides.clear()
