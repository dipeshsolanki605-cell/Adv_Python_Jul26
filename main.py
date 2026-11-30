"""Main entry point for the CampusHub ERP REST API and weekly demonstrations."""
import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Process, Queue
from pathlib import Path

from fastapi import FastAPI

from api.students import router as students_router
from api.faculty import router as faculty_router
from api.courses import router as courses_router
from api.enrollments import router as enrollments_router
from app.services import get_services
from app.services.async_service import load_all_data, generate_all_reports
from app.utils.file_manager import ReportWriter
from app.utils.generators import student_report, faculty_report, course_report
from database.db import database


app = FastAPI(
    title="CampusHub ERP - College Management System",
    description="A college management backend for students, faculty, courses and enrollments.",
    version="1.0.0",
)
app.include_router(students_router)
app.include_router(faculty_router)
app.include_router(courses_router)
app.include_router(enrollments_router)


@app.get("/")
def home():
    return {"message": "Welcome to CampusHub ERP", "docs": "/docs"}


def _write_report(title, items, filename):
    print(f"Generating {title}...")
    with ReportWriter(filename) as report:
        for item in items:
            report.write(str(item.to_dict()) + "\n")
    print(f"{title} Completed")
    return filename


def generate_reports_concurrently(student_service, faculty_service, course_service, reports_dir):
    """Generate student, faculty and course reports using separate threads."""
    reports_dir = Path(reports_dir)
    jobs = [
        ("Student Report", student_report(student_service), reports_dir / "students.txt"),
        ("Faculty Report", faculty_report(faculty_service), reports_dir / "faculty.txt"),
        ("Course Report", course_report(course_service), reports_dir / "courses.txt"),
    ]
    with ThreadPoolExecutor(max_workers=3) as executor:
        futures = [executor.submit(_write_report, *job) for job in jobs]
        return [future.result() for future in futures]


def _calculate_summary(counts, result_queue):
    result_queue.put({
        "total_students": counts[0],
        "total_faculty": counts[1],
        "total_courses": counts[2],
        "total_enrollments": counts[3],
    })


def calculate_summary_with_process(student_count, faculty_count, course_count, enrollment_count):
    """Calculate the application totals in a separate process."""
    result_queue = Queue()
    process = Process(
        target=_calculate_summary,
        args=((student_count, faculty_count, course_count, enrollment_count), result_queue),
    )
    process.start()
    result = result_queue.get()
    process.join()
    return result


def run_demo():
    """Run asynchronous loading, threaded reports and process-based totals."""
    database.create_tables()
    services = get_services()
    reports_dir = Path(__file__).resolve().parent / "reports"
    reports_dir.mkdir(exist_ok=True)

    print("\n--- Asynchronous data loading ---")
    loaded = asyncio.run(
        load_all_data(
            services["students"], services["faculty"],
            services["courses"], services["enrollments"],
        )
    )
    asyncio.run(
        generate_all_reports(
            services["students"], services["faculty"], services["courses"]
        )
    )

    print("\n--- Threaded report generation ---")
    generate_reports_concurrently(
        services["students"], services["faculty"], services["courses"], reports_dir
    )

    print("\n--- Multiprocessing summary ---")
    summary = calculate_summary_with_process(*(len(items) for items in loaded))
    for key, value in summary.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CampusHub ERP")
    parser.add_argument(
        "--demo", action="store_true",
        help="Run asynchronous, threaded report and multiprocessing demonstrations",
    )
    args = parser.parse_args()
    if args.demo:
        run_demo()
    else:
        import uvicorn
        uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
