"""Abstract interfaces shared by people in the college."""
from abc import ABC, abstractmethod
from app.core.metaclasses import ModelMeta


class Person(ABC, metaclass=ModelMeta):
    """Base interface for Student and Faculty."""

    @abstractmethod
    def display_details(self):
        """Print or return the person's details."""

    @abstractmethod
    def to_dict(self):
        """Return the person's details as a dictionary."""
