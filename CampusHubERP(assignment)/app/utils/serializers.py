"""JSON import/export helpers for all CampusHub data."""
import json
from pathlib import Path
from app.utils.logger import logger

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


def _save(filename, records):
    path = DATA_DIR / filename
    data = [record.to_dict() if hasattr(record, "to_dict") else record for record in records]
    path.write_text(json.dumps(data, indent=4), encoding="utf-8")
    logger.info("Saved %s record(s) to %s", len(data), path.name)
    return path


def _load(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError(f"{filename} must contain a JSON list.")
    return data


def save_students_json(records): return _save("students.json", records)
def load_students_json(): return _load("students.json")
def save_faculty_json(records): return _save("faculty.json", records)
def load_faculty_json(): return _load("faculty.json")
def save_courses_json(records): return _save("courses.json", records)
def load_courses_json(): return _load("courses.json")
def save_enrollments_json(records): return _save("enrollments.json", records)
def load_enrollments_json(): return _load("enrollments.json")


def export_data(student_service, faculty_service, course_service, enrollment_service):
    """Export all current records as JSON files and return their paths."""
    return [
        save_students_json(student_service.list_students()),
        save_faculty_json(faculty_service.list_faculty()),
        save_courses_json(course_service.list_courses()),
        save_enrollments_json(enrollment_service.list_enrollments()),
    ]


def import_data(repository):
    """Import JSON records into an empty or existing database (skip duplicates)."""
    counts = {"students": 0, "faculty": 0, "courses": 0, "enrollments": 0}
    for item in load_students_json():
        if not repository.get_student(item["student_id"]):
            repository.add_student(item)
            counts["students"] += 1
    for item in load_faculty_json():
        if not repository.get_faculty(item["faculty_id"]):
            repository.add_faculty(item)
            counts["faculty"] += 1
    for item in load_courses_json():
        if not repository.get_course(item["course_code"]):
            repository.add_course(item)
            counts["courses"] += 1
    for item in load_enrollments_json():
        if not repository.get_enrollment(item["enrollment_id"]):
            repository.add_enrollment(item)
            counts["enrollments"] += 1
    logger.info("Imported JSON data: %s", counts)
    return counts
