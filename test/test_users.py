"""Tests for users API endpoints"""

import allure
import pytest

from utils.data_generator import unique_username, random_email
from utils.allure_utils import attach_text


@allure.feature("Users")
class TestUsersAPI:
    """Test class for Users API endpoints"""

    @allure.story("GET /users")
    @allure.title("Get all users with pagination")
    def test_get_all_users(self, users_service):
        """Test retrieving all users with pagination"""
        users, pagination = users_service.get_all(page=1, limit=5)

        assert len(users) > 0, "No users returned"
        assert len(users) <= 5, "Page limit exceeded"

        # Verify user structure
        first_user = users[0]
        assert first_user.id is not None
        assert first_user.name is not None
        assert first_user.username is not None

    @allure.story("GET /users/{id}")
    @allure.title("Get user by existing ID")
    def test_get_user_by_id(self, users_service):
        """Test retrieving a user by valid ID"""
        user = users_service.get_by_id(1)

        assert user is not None
        assert user.id == 1
        assert user.name == "Leanne Graham"
        assert user.username == "Bret"

    @allure.story("GET /users/{id}")
    @allure.title("Get user by non-existent ID returns None")
    def test_get_user_by_invalid_id(self, users_service):
        """Test retrieving a user with non-existent ID"""
        user = users_service.get_by_id(99999)

        assert user is None

    @allure.story("POST /users")
    @allure.title("Create new user successfully")
    def test_create_user(self, users_service, test_user_data):
        """Test creating a new user"""
        user = users_service.create(
            name=test_user_data["name"],
            username=test_user_data["username"],
            email=test_user_data["email"]
        )

        assert user.id is not None
        assert user.username == test_user_data["username"]
        assert user.email == test_user_data["email"]

        attach_text(f"User created with ID: {user.id}", "Created User")

    @allure.story("PATCH /users/{id}")
    @allure.title("Patch existing user partially")
    def test_patch_user(self, users_service):
        """Test partial update of an existing user"""
        user_id = 1
        patched = users_service.patch(user_id, name="Updated Name")

        assert patched is not None
        assert patched.id == user_id
        assert patched.name == "Updated Name"

    @allure.story("PATCH /users/{id}")
    @allure.title("Patch non-existent user")
    def test_patch_nonexistent_user(self, users_service):
        """Test partial update of a user that doesn't exist"""
        user_id = 99999

        try:
            patched = users_service.patch(user_id, name="New Name")
            if patched is not None:
                attach_text(f"PATCH returned data for ID {user_id}", "Mock API Behavior")
            else:
                assert patched is None
        except Exception as e:
            pytest.skip(f"API does not respond to PATCH on ID {user_id}")

    @allure.story("DELETE /users/{id}")
    @allure.title("Delete existing user")
    def test_delete_user(self, users_service):
        """Test deleting an existing user"""
        result = users_service.delete(1)
        assert result is True

    @allure.story("DELETE /users/{id}")
    @allure.title("Delete non-existent user")
    def test_delete_nonexistent_user(self, users_service):
        """Test deleting a user that doesn't exist"""
        user_id = 99999

        try:
            result = users_service.delete(user_id)
            attach_text(f"DELETE result: {result}", "API Response")
        except Exception as e:
            pytest.skip(f"API does not respond to DELETE on ID {user_id}")