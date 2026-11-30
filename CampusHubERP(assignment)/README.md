# CampusHub ERP – College Management System

CampusHub ERP is a Python backend project built according to the nine-week incremental project assignment. It manages students, faculty, courses and enrollments.

## 1. Requirements

- Python 3.10 or newer
- pip

## 2. Install dependencies

Open a terminal in the `CampusHubERP` project folder and run:

```bash
python -m pip install -r requirements.txt
```

## 3. Run the REST API

Run:

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

Open the interactive API documentation:

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/` for the home endpoint

In GitHub Codespaces, open the **Ports** tab, find port `8000`, and open the forwarded address in a browser. Add `/docs` to that address to view the API documentation.

The SQLite database is stored in `data/campushub.db`. The supplied database contains sample records. If the database file is absent, the application creates the database tables automatically when it starts.

## 4. Available REST API operations

| Module | Method | Endpoint | Purpose |
|---|---|---|---|
| Students | GET | `/students` | List students |
| Students | GET | `/students/{student_id}` | Find one student |
| Students | POST | `/students` | Add a student |
| Students | PUT | `/students/{student_id}` | Update a student |
| Students | DELETE | `/students/{student_id}` | Delete a student |
| Faculty | GET | `/faculty` | List faculty |
| Faculty | GET | `/faculty/{faculty_id}` | Find one faculty member |
| Faculty | POST | `/faculty` | Add faculty |
| Faculty | PUT | `/faculty/{faculty_id}` | Update faculty |
| Faculty | DELETE | `/faculty/{faculty_id}` | Delete faculty |
| Courses | GET | `/courses` | List courses |
| Courses | GET | `/courses/{course_code}` | Find one course |
| Courses | POST | `/courses` | Add a course |
| Courses | PUT | `/courses/{course_code}` | Update a course |
| Courses | DELETE | `/courses/{course_code}` | Delete a course |
| Enrollments | GET | `/enrollments` | List enrollments |
| Enrollments | POST | `/enrollments` | Enroll a student in a course |
| Enrollments | DELETE | `/enrollments/{enrollment_id}` | Remove an enrollment |

### Example request bodies

Add a student (`POST /students`):

```json
{
  "name": "Aarav Patel",
  "age": 20,
  "email": "aarav@example.com",
  "department": "Computer Science"
}
```

Add a faculty member (`POST /faculty`):

```json
{
  "name": "Neha Sharma",
  "age": 35,
  "email": "neha@example.com",
  "department": "Computer Science"
}
```

Add a course (`POST /courses`):

```json
{
  "course_name": "Python Programming",
  "credits": 4
}
```

Create an enrollment (`POST /enrollments`):

```json
{
  "student_id": "ST001",
  "course_code": "CS001"
}
```

The application generates IDs: `ST001` for students, `FC001` for faculty, `CS001` for courses and `EN001` for enrollments, based on existing records.

## 5. Run the Week 4 and Week 5 demonstration

Run:

```bash
python main.py --demo
```

This demonstrates asynchronous data loading and report generation, threaded report writing, and a multiprocessing summary. Text reports are saved in `reports/`.

## 6. Run the unit tests

Run:

```bash
python -m pytest -q
```

## 7. Concepts covered

- **Week 1:** Classes, inheritance, abstract base classes, descriptors and metaclasses.
- **Week 2:** Service classes, decorators, closure-based ID generation, `map()`, `filter()` and `sorted()`.
- **Week 3:** Generators, a custom student iterator and a report-writing context manager.
- **Week 4:** Threading for report generation and multiprocessing for summary calculations.
- **Week 5:** `asyncio`, `async`/`await` and `asyncio.gather()`.
- **Week 6:** JSON serialization, import/export and regular-expression validation.
- **Week 7:** SQLite, SQLAlchemy ORM and repository-based database operations.
- **Week 8:** REST APIs using FastAPI.
- **Week 9:** Unit tests, logging, error handling, Singleton, Factory and Repository patterns.

## 8. Project structure

```text
CampusHubERP/
├── app/
│   ├── core/
│   ├── models/
│   ├── services/
│   └── utils/
├── database/
│   ├── db.py
│   ├── models.py
│   └── repository.py
├── api/
│   ├── students.py
│   ├── faculty.py
│   ├── courses.py
│   └── enrollments.py
├── main.py
├── reports/
├── data/
├── logs/
├── tests/
├── requirements.txt
└── README.md
```

This is a classroom backend project. It does not include a separate graphical frontend or production authentication.
