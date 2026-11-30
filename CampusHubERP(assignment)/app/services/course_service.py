"""Business logic for courses."""
from app.services import make_id_generator, next_number
from app.core.validators import validate_course_code
from app.utils.decorators import log_decorator, time_decorator
from app.utils.logger import logger
from app.models.course import Course


class CourseService:
    def __init__(self, repository):
        self.repository = repository
        self._new_id = make_id_generator("CS", next_number(repository.list_courses(), "course_code", "CS"))

    @log_decorator
    @time_decorator
    def add_course(self, course_name, credits):
        course_code = self._new_id()
        data = {"course_code": validate_course_code(course_code), "course_name": course_name, "credits": credits}
        Course(**data)
        result = self.repository.add_course(data)
        logger.info("Course Added: %s", course_code)
        return result

    @log_decorator
    @time_decorator
    def remove_course(self, course_code):
        validate_course_code(course_code)
        deleted = self.repository.delete_course(course_code)
        if deleted: logger.info("Course Deleted: %s", course_code)
        return deleted

    @log_decorator
    @time_decorator
    def update_course(self, course_code, **changes):
        validate_course_code(course_code)
        current = self.repository.get_course(course_code)
        if not current:
            return None
        values = {"course_code": course_code, "course_name": current.course_name, "credits": current.credits}
        values.update({key: value for key, value in changes.items() if value is not None})
        Course(**values)
        result = self.repository.update_course(course_code, changes)
        if result: logger.info("Course Updated: %s", course_code)
        return result

    @log_decorator
    @time_decorator
    def get_course(self, course_code):
        validate_course_code(course_code)
        return self.repository.get_course(course_code)

    @log_decorator
    @time_decorator
    def list_courses(self):
        return sorted(self.repository.list_courses(), key=lambda c: c.course_name.lower())
