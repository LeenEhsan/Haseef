import os
import sys
import tempfile
from pathlib import Path

import pytest

# Must be set before the Backend modules are imported
_db_dir = tempfile.mkdtemp()
os.environ["DATABASE_URL"] = f"sqlite:///{_db_dir}/test.db"
os.environ["SECRET_KEY"] = "test-secret-key-for-automated-tests"
os.environ["COOKIE_SECURE"] = "false"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from fastapi.testclient import TestClient  # noqa: E402

from Backend.database import Base, engine  # noqa: E402
from Backend.main import app  # noqa: E402

USER = {"name": "Test User", "national_id": "1000000001", "password": "pass1234"}


@pytest.fixture
def client():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def user_client(client):
    client.post("/auth/register", json=USER)
    assert client.post("/auth/login", json=USER).status_code == 200
    return client
