# tests/test_auth.py - Login and Register test cases for ReqRes

from utils.api_helper import post

class TestLogin:
    """Test suite for POST /login endpoint"""

    def test_login_success_status_code(self):
        """TC21: POST login with valid credentials - should return 200"""
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "cityslicka"
        }
        response = post("/login", payload)
        assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    def test_login_success_returns_token(self):
        """TC22: POST login - response should contain a token"""
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "cityslicka"
        }
        response = post("/login", payload)
        body = response.json()
        assert "token" in body, "Token not found in login response"
        assert len(body["token"]) > 0, "Token is empty"

    def test_login_missing_password_returns_400(self):
        """TC23: POST login without password - should return 400"""
        payload = {"email": "eve.holt@reqres.in"}
        response = post("/login", payload)
        assert response.status_code == 400, f"Expected 400 but got {response.status_code}"

    def test_login_missing_password_error_message(self):
        """TC24: POST login without password - should return error message"""
        payload = {"email": "eve.holt@reqres.in"}
        response = post("/login", payload)
        body = response.json()
        assert "error" in body, "Error message not present in response"
        assert body["error"] == "Missing password", f"Unexpected error: {body['error']}"

    def test_login_uses_auth_token_fixture(self, auth_token):
        """TC25: Verify auth token fixture returns a valid token string"""
        assert isinstance(auth_token, str), "Token should be a string"
        assert len(auth_token) > 0, "Token should not be empty"


class TestRegister:
    """Test suite for POST /register endpoint"""

    def test_register_success_status_code(self):
        """TC26: POST register with valid data - should return 200"""
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "pistol"
        }
        response = post("/register", payload)
        assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    def test_register_success_returns_token(self):
        """TC27: POST register - response should contain token and id"""
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "pistol"
        }
        response = post("/register", payload)
        body = response.json()
        assert "token" in body, "Token not in register response"
        assert "id" in body, "ID not in register response"

    def test_register_missing_password_returns_400(self):
        """TC28: POST register without password - should return 400"""
        payload = {"email": "eve.holt@reqres.in"}
        response = post("/register", payload)
        assert response.status_code == 400, f"Expected 400 but got {response.status_code}"