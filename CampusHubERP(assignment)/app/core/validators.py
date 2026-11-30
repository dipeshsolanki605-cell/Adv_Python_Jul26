"""Regular-expression validators used by services and API requests."""
import re

EMAIL_PATTERN = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
STUDENT_ID_PATTERN = re.compile(r"^ST\d{3}$")
FACULTY_ID_PATTERN = re.compile(r"^FC\d{3}$")
COURSE_CODE_PATTERN = re.compile(r"^CS\d{3}$")


def _check(value: str, pattern: re.Pattern, label: str) -> str:
    if not isinstance(value, str) or not pattern.fullmatch(value.strip()):
        raise ValueError(f"Invalid {label} format: {value!r}.")
    return value.strip()


def validate_email(value: str) -> str:
    return _check(value, EMAIL_PATTERN, "email")


def validate_student_id(value: str) -> str:
    return _check(value, STUDENT_ID_PATTERN, "student ID (expected ST001)")


def validate_faculty_id(value: str) -> str:
    return _check(value, FACULTY_ID_PATTERN, "faculty ID (expected FC001)")


def validate_course_code(value: str) -> str:
    return _check(value, COURSE_CODE_PATTERN, "course code (expected CS101)")
