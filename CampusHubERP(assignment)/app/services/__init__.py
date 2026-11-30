"""Shared service helpers and service construction for CampusHub ERP."""
from functools import lru_cache


def make_id_generator(prefix: str, start: int = 1):
    """Create a closure that returns IDs such as ST001, FC001 and CS001."""
    counter = start

    def generate():
        nonlocal counter
        value = f"{prefix}{counter:03d}"
        counter += 1
        return value

    return generate


def next_number(records, id_key: str, prefix: str) -> int:
    """Return the next numeric suffix after the highest existing record ID."""
    numbers = []
    for record in records:
        value = getattr(record, id_key, "")
        if isinstance(value, str) and value.startswith(prefix):
            suffix = value[len(prefix):]
            if suffix.isdigit():
                numbers.append(int(suffix))
    return max(numbers, default=0) + 1


@lru_cache(maxsize=1)
def get_repository():
    """Return the shared repository used by the REST API."""
    from database.repository import Repository

    return Repository()


def get_services():
    """Create the service layer used by API requests."""
    from app.services.student_service import StudentService
    from app.services.faculty_service import FacultyService
    from app.services.course_service import CourseService
    from app.services.enrollment_service import EnrollmentService

    repository = get_repository()
    return {
        "students": StudentService(repository),
        "faculty": FacultyService(repository),
        "courses": CourseService(repository),
        "enrollments": EnrollmentService(repository),
    }
