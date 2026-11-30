"""Student domain model."""
from app.core.abc_interfaces import Person
from app.core.descriptors import NonEmptyString, ValidEmail, AgeRange


class Student(Person):
    name = NonEmptyString()
    email = ValidEmail()
    age = AgeRange()
    department = NonEmptyString()

    def __init__(self, student_id: str, name: str, age: int, email: str, department: str):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.email = email
        self.department = department

    def display_details(self):
        details = f"Student ID: {self.student_id} | Name: {self.name} | Age: {self.age} | Email: {self.email} | Department: {self.department}"
        print(details)
        return details

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "email": self.email,
            "department": self.department,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }
