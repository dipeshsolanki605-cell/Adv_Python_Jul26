"""Course domain model."""
from app.core.metaclasses import ModelMeta
from app.core.descriptors import NonEmptyString


class Course(metaclass=ModelMeta):
    course_code = NonEmptyString()
    course_name = NonEmptyString()

    def __init__(self, course_code: str, course_name: str, credits: int):
        if isinstance(credits, bool) or not isinstance(credits, int) or credits <= 0:
            raise ValueError("Credits must be a positive integer.")
        self.course_code = course_code
        self.course_name = course_name
        self.credits = credits

    def display_details(self):
        details = f"Course Code: {self.course_code} | Course Name: {self.course_name} | Credits: {self.credits}"
        print(details)
        return details

    def to_dict(self):
        return {
            "course_code": self.course_code,
            "course_name": self.course_name,
            "credits": self.credits,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
