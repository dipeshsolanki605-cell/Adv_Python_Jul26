from app.services.student_service import StudentService
from app.services.course_service import CourseService
from app.services.enrollment_service import EnrollmentService


def test_enrollment_add_search_delete(repository):
    student = StudentService(repository).add_student("Sam Lee", 20, "sam@example.com", "IT")
    course = CourseService(repository).add_course("Database Systems", 3)
    service = EnrollmentService(repository)
    enrollment = service.enroll_student(student.student_id, course.course_code)
    assert enrollment.enrollment_id == "EN001"
    assert service.get_enrollment("EN001").student_id == "ST001"
    assert service.remove_enrollment("EN001") is True
    assert service.get_enrollment("EN001") is None
