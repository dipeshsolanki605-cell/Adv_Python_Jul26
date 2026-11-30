"""Business logic for faculty records."""
from app.services import make_id_generator, next_number
from app.core.validators import validate_email, validate_faculty_id
from app.utils.decorators import log_decorator, time_decorator
from app.utils.logger import logger
from app.models.faculty import Faculty


class FacultyService:
    def __init__(self, repository):
        self.repository = repository
        self._new_id = make_id_generator("FC", next_number(repository.list_faculty(), "faculty_id", "FC"))

    @log_decorator
    @time_decorator
    def add_faculty(self, name, age, email, department):
        faculty_id = self._new_id()
        data = {"faculty_id": validate_faculty_id(faculty_id), "name": name, "age": age, "email": validate_email(email), "department": department}
        Faculty(**data)
        result = self.repository.add_faculty(data)
        logger.info("Faculty Added: %s", faculty_id)
        return result

    @log_decorator
    @time_decorator
    def remove_faculty(self, faculty_id):
        validate_faculty_id(faculty_id)
        deleted = self.repository.delete_faculty(faculty_id)
        if deleted: logger.info("Faculty Deleted: %s", faculty_id)
        return deleted

    @log_decorator
    @time_decorator
    def update_faculty(self, faculty_id, **changes):
        validate_faculty_id(faculty_id)
        if changes.get("email"): changes["email"] = validate_email(changes["email"])
        current = self.repository.get_faculty(faculty_id)
        if not current:
            return None
        values = {"faculty_id": faculty_id, "name": current.name, "age": current.age, "email": current.email, "department": current.department}
        values.update({key: value for key, value in changes.items() if value is not None})
        Faculty(**values)
        result = self.repository.update_faculty(faculty_id, changes)
        if result: logger.info("Faculty Updated: %s", faculty_id)
        return result

    @log_decorator
    @time_decorator
    def get_faculty(self, faculty_id):
        validate_faculty_id(faculty_id)
        return self.repository.get_faculty(faculty_id)

    @log_decorator
    @time_decorator
    def list_faculty(self):
        return sorted(self.repository.list_faculty(), key=lambda f: f.name.lower())

    def filter_by_department(self, department):
        return list(filter(lambda faculty: faculty.department.lower() == department.lower(), self.list_faculty()))
