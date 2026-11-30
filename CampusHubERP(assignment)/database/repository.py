"""Repository layer: all SQLAlchemy CRUD operations live here."""
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from database.db import database
from database.models import StudentRecord, FacultyRecord, CourseRecord, EnrollmentRecord
from app.models.student import Student
from app.models.faculty import Faculty
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.models.factory import ModelFactory


class RepositoryError(Exception):
    """Base exception for repository errors."""


class DuplicateRecordError(RepositoryError):
    pass


class RelatedRecordError(RepositoryError):
    pass


class Repository:
    """Provides database operations and returns simple domain objects."""

    def __init__(self, db=database):
        self.db = db

    def _run(self, action):
        session = self.db.get_session()
        try:
            return action(session)
        except IntegrityError as exc:
            session.rollback()
            raise DuplicateRecordError("A record with the same ID/email already exists, or a related record is missing.") from exc
        finally:
            session.close()

    @staticmethod
    def _student_obj(row):
        obj = ModelFactory.create("student", student_id=row.student_id, name=row.name, age=row.age, email=row.email, department=row.department)
        obj.created_at, obj.updated_at = row.created_at, row.updated_at
        return obj

    @staticmethod
    def _faculty_obj(row):
        obj = ModelFactory.create("faculty", faculty_id=row.faculty_id, name=row.name, age=row.age, email=row.email, department=row.department)
        obj.created_at, obj.updated_at = row.created_at, row.updated_at
        return obj

    @staticmethod
    def _course_obj(row):
        obj = ModelFactory.create("course", course_code=row.course_code, course_name=row.course_name, credits=row.credits)
        obj.created_at, obj.updated_at = row.created_at, row.updated_at
        return obj

    @staticmethod
    def _enrollment_obj(row):
        obj = Enrollment(row.enrollment_id, row.student_id, row.course_code)
        obj.created_at, obj.updated_at = row.created_at, row.updated_at
        return obj

    # Student CRUD
    def add_student(self, data):
        def action(s):
            row = StudentRecord(**{k: data[k] for k in ("student_id", "name", "age", "email", "department")})
            s.add(row); s.commit(); s.refresh(row)
            return self._student_obj(row)
        return self._run(action)

    def get_student(self, student_id):
        return self._run(lambda s: (lambda row: self._student_obj(row) if row else None)(s.get(StudentRecord, student_id)))

    def list_students(self):
        return self._run(lambda s: [self._student_obj(r) for r in s.scalars(select(StudentRecord).order_by(StudentRecord.name)).all()])

    def update_student(self, student_id, data):
        def action(s):
            row = s.get(StudentRecord, student_id)
            if not row: return None
            for key in ("name", "age", "email", "department"):
                if key in data and data[key] is not None: setattr(row, key, data[key])
            s.commit(); s.refresh(row)
            return self._student_obj(row)
        return self._run(action)

    def delete_student(self, student_id):
        def action(s):
            row = s.get(StudentRecord, student_id)
            if not row: return False
            s.delete(row); s.commit(); return True
        return self._run(action)

    # Faculty CRUD
    def add_faculty(self, data):
        def action(s):
            row = FacultyRecord(**{k: data[k] for k in ("faculty_id", "name", "age", "email", "department")})
            s.add(row); s.commit(); s.refresh(row)
            return self._faculty_obj(row)
        return self._run(action)

    def get_faculty(self, faculty_id):
        return self._run(lambda s: (lambda row: self._faculty_obj(row) if row else None)(s.get(FacultyRecord, faculty_id)))

    def list_faculty(self):
        return self._run(lambda s: [self._faculty_obj(r) for r in s.scalars(select(FacultyRecord).order_by(FacultyRecord.name)).all()])

    def update_faculty(self, faculty_id, data):
        def action(s):
            row = s.get(FacultyRecord, faculty_id)
            if not row: return None
            for key in ("name", "age", "email", "department"):
                if key in data and data[key] is not None: setattr(row, key, data[key])
            s.commit(); s.refresh(row)
            return self._faculty_obj(row)
        return self._run(action)

    def delete_faculty(self, faculty_id):
        def action(s):
            row = s.get(FacultyRecord, faculty_id)
            if not row: return False
            s.delete(row); s.commit(); return True
        return self._run(action)

    # Course CRUD
    def add_course(self, data):
        def action(s):
            row = CourseRecord(**{k: data[k] for k in ("course_code", "course_name", "credits")})
            s.add(row); s.commit(); s.refresh(row)
            return self._course_obj(row)
        return self._run(action)

    def get_course(self, course_code):
        return self._run(lambda s: (lambda row: self._course_obj(row) if row else None)(s.get(CourseRecord, course_code)))

    def list_courses(self):
        return self._run(lambda s: [self._course_obj(r) for r in s.scalars(select(CourseRecord).order_by(CourseRecord.course_name)).all()])

    def update_course(self, course_code, data):
        def action(s):
            row = s.get(CourseRecord, course_code)
            if not row: return None
            for key in ("course_name", "credits"):
                if key in data and data[key] is not None: setattr(row, key, data[key])
            s.commit(); s.refresh(row)
            return self._course_obj(row)
        return self._run(action)

    def delete_course(self, course_code):
        def action(s):
            row = s.get(CourseRecord, course_code)
            if not row: return False
            s.delete(row); s.commit(); return True
        return self._run(action)

    # Enrollment CRUD
    def add_enrollment(self, data):
        def action(s):
            row = EnrollmentRecord(**{k: data[k] for k in ("enrollment_id", "student_id", "course_code")})
            s.add(row); s.commit(); s.refresh(row)
            return self._enrollment_obj(row)
        return self._run(action)

    def get_enrollment(self, enrollment_id):
        return self._run(lambda s: (lambda row: self._enrollment_obj(row) if row else None)(s.get(EnrollmentRecord, enrollment_id)))

    def list_enrollments(self):
        return self._run(lambda s: [self._enrollment_obj(r) for r in s.scalars(select(EnrollmentRecord).order_by(EnrollmentRecord.enrollment_id)).all()])

    def delete_enrollment(self, enrollment_id):
        def action(s):
            row = s.get(EnrollmentRecord, enrollment_id)
            if not row: return False
            s.delete(row); s.commit(); return True
        return self._run(action)
