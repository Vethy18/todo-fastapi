# tests/conftest.py
import sys
import os
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine, Session
from sqlalchemy.orm import sessionmaker

# --- ajoute le dossier racine du projet dans sys.path ---
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.main import app as fastapi_app
from app.database import get_session
import app.models  # noqa: F401

if Path("test.db").exists():
    os.remove("test.db")

TEST_SQLITE_URL = "sqlite:///./test.db"
engine = create_engine(TEST_SQLITE_URL, connect_args={"check_same_thread": False})

# Create tables
SQLModel.metadata.create_all(engine)

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_test_session():
    with Session(engine) as session:
        yield session

fastapi_app.dependency_overrides[get_session] = get_test_session


@pytest.fixture(scope="module")
def client():
    """
    offer a client of test FastAPI using  SQLite temporarely.
    """
    SQLModel.metadata.create_all(engine)
    with TestClient(fastapi_app) as c:
        yield c
