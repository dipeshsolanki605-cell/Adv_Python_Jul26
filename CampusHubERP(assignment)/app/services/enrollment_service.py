"""Business logic for course enrollments."""
from app.services import make_id_generator, next_number
from app.utils.decorators import log_decorator, time_decorator
from app.utils.logger import logger
from app.core.validators import validate_student_id, validate_course_code


class EnrollmentService:
    def __init__(self, repository):
        self.repository = repository
        self._new_id = make_id_generator("EN", next_number(repository.list_enrollments(), "enrollment_id", "EN"))

    @log_decorator
    @time_decorator
    def enroll_student(self, student_id, course_code):
        validate_student_id(student_id)
        validate_course_code(course_code)
        if not self.repository.get_student(student_id):
            raise ValueError("Student not found. Please enter an existing student ID.")
        if not self.repository.get_course(course_code):
            raise ValueError("Course not found. Please enter an existing course code.")
        enrollment_id = self._new_id()
        result = self.repository.add_enrollment({"enrollment_id": enrollment_id, "student_id": student_id, "course_code": course_code})
        logger.info("Enrollment Created: %s", enrollment_id)
        return result

    @log_decorator
    @time_decorator
    def remove_enrollment(self, enrollment_id):
        deleted = self.repository.delete_enrollment(enrollment_id)
        if deleted: logger.info("Enrollment Deleted: %s", enrollment_id)
        return deleted

    @log_decorator
    @time_decorator
    def get_enrollment(self, enrollment_id):
        return self.repository.get_enrollment(enrollment_id)

    @log_decorator
    @time_decorator
    def list_enrollments(self):
        return self.repository.list_enrollments()
