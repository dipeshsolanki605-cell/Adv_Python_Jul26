import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from database.models import Base
from database.db import Database
from database.repository import Repository


class TestDatabase:
    """Small database wrapper used only by tests."""
    def __init__(self):
        self.engine = create_engine(
            "sqlite://",
            connect_args={"check_same_thread": False},
            poolclass=StaticPool,
            future=True,
        )
        self.SessionLocal = sessionmaker(bind=self.engine, autoflush=False, autocommit=False, future=True)
        Base.metadata.create_all(self.engine)

    def get_session(self):
        return self.SessionLocal()

    def create_tables(self):
        Base.metadata.create_all(self.engine)

    def dispose(self):
        self.engine.dispose()


@pytest.fixture
def test_db():
    db = TestDatabase()
    yield db
    db.dispose()


@pytest.fixture
def repository(test_db):
    return Repository(test_db)
