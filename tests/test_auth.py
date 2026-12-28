import pytest

from Backend.database import SessionLocal
from Backend.model import User
from conftest import USER


def test_register_login_and_current_user(user_client):
    assert user_client.get("/auth/me").json() == {
        "national_id": USER["national_id"],
        "name": USER["name"],
    }


def test_password_is_stored_hashed(user_client):
    with SessionLocal() as db:
        assert db.query(User).one().password.startswith("$argon2")


def test_wrong_password_is_rejected(client):
    client.post("/auth/register", json=USER)
    response = client.post("/auth/login", json={**USER, "password": "wrong"})
    assert response.status_code == 401


def test_duplicate_national_id_is_rejected(client):
    client.post("/auth/register", json=USER)
    assert client.post("/auth/register", json=USER).status_code == 400


@pytest.mark.parametrize("national_id", ["123", "12345678901", "abcdefghij"])
def test_national_id_must_be_ten_digits(client, national_id):
    response = client.post("/auth/register", json={**USER, "national_id": national_id})
    assert response.status_code == 400


def test_logout_ends_the_session(user_client):
    user_client.post("/auth/logout")
    assert user_client.get("/auth/me").status_code == 401


def test_invalid_token_is_rejected(client):
    client.cookies.set("access_token", "not-a-token")
    assert client.get("/auth/me").status_code == 401
