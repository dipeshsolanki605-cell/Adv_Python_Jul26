"""Business logic for student records."""
from app.services import make_id_generator, next_number
from app.core.validators import validate_email, validate_student_id
from app.utils.decorators import log_decorator, time_decorator
from app.utils.logger import logger
from app.models.student import Student


class StudentService:
    def __init__(self, repository):
        self.repository = repository
        self._new_id = make_id_generator("ST", next_number(repository.list_students(), "student_id", "ST"))

    @log_decorator
    @time_decorator
    def add_student(self, name, age, email, department):
        student_id = self._new_id()
        data = {"student_id": validate_student_id(student_id), "name": name, "age": age, "email": validate_email(email), "department": department}
        Student(**data)  # Run descriptor validation before saving to the database.
        result = self.repository.add_student(data)
        logger.info("Student Added: %s", student_id)
        return result

    @log_decorator
    @time_decorator
    def remove_student(self, student_id):
        validate_student_id(student_id)
        deleted = self.repository.delete_student(student_id)
        if deleted: logger.info("Student Deleted: %s", student_id)
        return deleted

    @log_decorator
    @time_decorator
    def update_student(self, student_id, **changes):
        validate_student_id(student_id)
        if changes.get("email"): changes["email"] = validate_email(changes["email"])
        current = self.repository.get_student(student_id)
        if not current:
            return None
        values = {"student_id": student_id, "name": current.name, "age": current.age, "email": current.email, "department": current.department}
        values.update({key: value for key, value in changes.items() if value is not None})
        Student(**values)  # Validate the complete updated record before saving.
        result = self.repository.update_student(student_id, changes)
        if result: logger.info("Student Updated: %s", student_id)
        return result

    @log_decorator
    @time_decorator
    def get_student(self, student_id):
        validate_student_id(student_id)
        return self.repository.get_student(student_id)

    @log_decorator
    @time_decorator
    def list_students(self):
        return sorted(self.repository.list_students(), key=lambda s: s.name.lower())

    def list_names_uppercase(self):
        return list(map(lambda student: student.name.upper(), self.list_students()))

    def filter_by_department(self, department):
        return list(filter(lambda student: student.department.lower() == department.lower(), self.list_students()))
