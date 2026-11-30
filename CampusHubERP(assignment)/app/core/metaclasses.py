"""Metaclass that adds timestamps to model classes and their objects."""
from datetime import datetime, timezone
from abc import ABCMeta


def utc_now():
    return datetime.now(timezone.utc)


class ModelMeta(ABCMeta):
    """Adds created_at and updated_at to each model class automatically."""

    def __new__(mcls, name, bases, namespace, **kwargs):
        namespace.setdefault("created_at", None)
        namespace.setdefault("updated_at", None)
        return super().__new__(mcls, name, bases, namespace, **kwargs)

    def __call__(cls, *args, **kwargs):
        obj = super().__call__(*args, **kwargs)
        now = utc_now()
        obj.created_at = getattr(obj, "created_at", None) or now
        obj.updated_at = getattr(obj, "updated_at", None) or now
        return obj
