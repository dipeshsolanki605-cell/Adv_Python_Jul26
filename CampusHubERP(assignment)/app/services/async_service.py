"""Asynchronous loading and report functions for Week 5."""
import asyncio
from app.utils.generators import student_report, faculty_report, course_report


async def load_students(student_service):
    print("Loading Students...")
    await asyncio.sleep(0.2)
    return student_service.list_students()


async def load_faculty(faculty_service):
    print("Loading Faculty...")
    await asyncio.sleep(0.2)
    return faculty_service.list_faculty()


async def load_courses(course_service):
    print("Loading Courses...")
    await asyncio.sleep(0.2)
    return course_service.list_courses()


async def load_enrollments(enrollment_service):
    print("Loading Enrollments...")
    await asyncio.sleep(0.2)
    return enrollment_service.list_enrollments()


async def load_all_data(student_service, faculty_service, course_service, enrollment_service):
    result = await asyncio.gather(
        load_students(student_service),
        load_faculty(faculty_service),
        load_courses(course_service),
        load_enrollments(enrollment_service),
    )
    print("All data loaded successfully.")
    return result


async def generate_student_report(student_service):
    await asyncio.sleep(0)
    result = [item.to_dict() for item in student_report(student_service)]
    print("Student Report Completed")
    return result


async def generate_faculty_report(faculty_service):
    await asyncio.sleep(0)
    result = [item.to_dict() for item in faculty_report(faculty_service)]
    print("Faculty Report Completed")
    return result


async def generate_course_report(course_service):
    await asyncio.sleep(0)
    result = [item.to_dict() for item in course_report(course_service)]
    print("Course Report Completed")
    return result


async def generate_all_reports(student_service, faculty_service, course_service):
    print("Generating Reports...")
    results = await asyncio.gather(
        generate_student_report(student_service),
        generate_faculty_report(faculty_service),
        generate_course_report(course_service),
    )
    print("All Reports Generated Successfully.")
    return results
