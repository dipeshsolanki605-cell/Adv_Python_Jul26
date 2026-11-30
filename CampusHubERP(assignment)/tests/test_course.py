import pytest

from app.core.validators import validate_course_code
from app.models.course import Course
from app.services.course_service import CourseService


def test_add_update_delete_course(repository):
    service = CourseService(repository)
    course = service.add_course("Python Programming", 4)
    assert course.course_code == "CS001"
    updated = service.update_course("CS001", credits=3)
    assert updated.credits == 3
    assert service.remove_course("CS001") is True
    assert service.get_course("CS001") is None


def test_course_code_and_credit_validation():
    assert validate_course_code("CS101") == "CS101"
    with pytest.raises(ValueError):
        validate_course_code("CS1")
    with pytest.raises(ValueError):
        Course("CS101", "Python Programming", 0)
