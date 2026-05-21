import pytest
from utils.api_helper import post

@pytest.fixture(scope="session")
def auth_token():
    payload = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }
    response = post("/login", payload)
    assert response.status_code == 200, "Login failed during fixture setup"
    token = response.json().get("token")
    assert token is not None, "Token not found in login response"
    print(f"I sm here {token}")
    return token

@pytest.fixture()
def new_user_payload():
    return {
        "name": "Keerthana",
        "job": "Senior QA Engineer"
    }


@pytest.fixture()
def updated_user_payload():
    """Fixture: Returns a sample user update payload"""
    return {
        "name": "Keerthana Bhaskaran",
        "job": "QA Lead"
    }