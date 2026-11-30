"""Reusable descriptors used to validate model attributes."""


class ValidatedField:
    """Base descriptor that stores a value in the instance dictionary."""

    def __set_name__(self, owner, name):
        self.name = name
        self.storage_name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.storage_name, None)

    def __set__(self, instance, value):
        self.validate(value)
        setattr(instance, self.storage_name, value)

    def validate(self, value):
        pass


class NonEmptyString(ValidatedField):
    """Accepts a non-empty string only."""

    def validate(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{self.name.replace('_', ' ').title()} cannot be empty.")


class ValidEmail(ValidatedField):
    """Basic email validation required by the assignment."""

    def validate(self, value):
        if not isinstance(value, str) or "@" not in value or value.startswith("@") or value.endswith("@"):
            raise ValueError("Email must contain a valid '@' symbol.")


class AgeRange(ValidatedField):
    """Checks that age is between 16 and 80."""

    def validate(self, value):
        if isinstance(value, bool) or not isinstance(value, int) or not 16 <= value <= 80:
            raise ValueError("Age must be an integer between 16 and 80.")
