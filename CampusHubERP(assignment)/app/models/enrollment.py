"""Enrollment domain model."""
from app.core.metaclasses import ModelMeta


class Enrollment(metaclass=ModelMeta):
    def __init__(self, enrollment_id: str, student_id: str, course_code: str):
        if not student_id or not course_code:
            raise ValueError("Student ID and course code are required for enrollment.")
        self.enrollment_id = enrollment_id
        self.student_id = student_id
        self.course_code = course_code

    def to_dict(self):
        return {
            "enrollment_id": self.enrollment_id,
            "student_id": self.student_id,
            "course_code": self.course_code,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }

    def display_details(self):
        details = f"Enrollment ID: {self.enrollment_id} | Student ID: {self.student_id} | Course Code: {self.course_code}"
        print(details)
        return details
