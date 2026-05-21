import pytest
from utils.api_helper import get

class TestGetUsers:

    def test_get_all_users_status_code(self):
        """TC01: GET all users - should return 200"""
        response = get("/users?page=1")
        assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    def test_get_all_users_returns_list(self):
        """TC02: GET all users - response should contain a data list"""
        response = get("/users?page=1")
        body = response.json()
        assert "data" in body, "Response does not contain 'data' key"
        assert isinstance(body["data"], list), "'data' is not a list"
        assert len(body["data"]) > 0, "User list is empty"

    def test_get_all_users_page_number(self):
        """TC03: GET users page 1 - page field should be 1"""
        response = get("/users?page=1")
        body = response.json()
        assert body["page"] == 1, f"Expected page 1 but got {body['page']}"

    def test_get_single_user_status_code(self):
        """TC04: GET single user by ID - should return 200"""
        response = get("/users/2")
        assert response.status_code == 200, f"Expected 200 but got {response.status_code}"

    def test_get_single_user_id_matches(self):
        """TC05: GET single user - returned ID should match requested ID"""
        response = get("/users/2")
        body = response.json()
        assert body["data"]["id"] == 2, f"Expected user ID 2 but got {body['data']['id']}"

    def test_get_single_user_has_email(self):
        """TC06: GET single user - user should have an email field"""
        response = get("/users/2")
        body = response.json()
        user = body["data"]
        assert "email" in user, "User does not have email field"
        assert "@" in user["email"], f"Invalid email format: {user['email']}"

    def test_get_nonexistent_user_returns_404(self):
        """TC07: GET user that does not exist - should return 404"""
        response = get("/users/9999")
        assert response.status_code == 404, f"Expected 404 but got {response.status_code}"

    def test_get_users_response_time(self):
        """TC08: GET users - response time should be under 3 seconds"""
        response = get("/users?page=1")
        elapsed = response.elapsed.total_seconds()
        assert elapsed < 3, f"Response too slow: {elapsed:.2f}s"

    @pytest.mark.parametrize("user_id", [1, 2, 3])
    def test_get_multiple_users_parametrized(self, user_id):
        """TC09: GET users with multiple IDs - all should return 200"""
        response = get(f"/users/{user_id}")
        assert response.status_code == 200, f"Failed for user_id={user_id}"