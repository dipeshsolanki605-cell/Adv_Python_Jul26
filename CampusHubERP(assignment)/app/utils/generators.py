"""Generators and a custom iterator for reports."""


def student_report(student_service):
    for student in student_service.list_students():
        yield student


def faculty_report(faculty_service):
    for faculty in faculty_service.list_faculty():
        yield faculty


def course_report(course_service):
    for course in course_service.list_courses():
        yield course


class StudentIterator:
    """Iterates through students one at a time."""

    def __init__(self, students):
        self._students = list(students)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._students):
            raise StopIteration
        item = self._students[self._index]
        self._index += 1
        return item
