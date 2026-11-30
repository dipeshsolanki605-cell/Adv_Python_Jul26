import pytest

from app.core.validators import validate_faculty_id
from app.services.faculty_service import FacultyService


def test_add_update_delete_faculty(repository):
    service = FacultyService(repository)
    faculty = service.add_faculty("Meera Joshi", 40, "meera@example.com", "IT")
    assert faculty.faculty_id == "FC001"
    updated = service.update_faculty("FC001", department="Computer Science")
    assert updated.department == "Computer Science"
    assert service.remove_faculty("FC001") is True
    assert service.get_faculty("FC001") is None


def test_faculty_id_validation():
    assert validate_faculty_id("FC001") == "FC001"
    with pytest.raises(ValueError):
        validate_faculty_id("F001")
