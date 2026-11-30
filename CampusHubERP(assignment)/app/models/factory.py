"""Factory Method used to create domain objects."""
from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course


class ModelFactory:
    @staticmethod
    def create(model_type: str, **values):
        model_type = model_type.strip().lower()
        constructors = {
            "student": Student,
            "faculty": Faculty,
            "course": Course,
        }
        if model_type not in constructors:
            raise ValueError(f"Unknown model type: {model_type}")
        return constructors[model_type](**values)
