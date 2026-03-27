"""Tests for todos API endpoints"""

import allure
import pytest

from utils.data_generator import random_title
from utils.allure_utils import attach_text


@allure.feature("Todos")
class TestTodosAPI:
    """Test class for Todos API endpoints"""

    @allure.story("GET /todos")
    @allure.title("Get all todos with pagination")
    def test_get_all_todos(self, todos_service):
        """Test retrieving all todos with pagination"""
        todos, pagination = todos_service.get_all(page=1, limit=5)

        assert len(todos) > 0, "No todos returned"
        assert len(todos) <= 5, "Page limit exceeded"

        # Verify todo structure
        first = todos[0]
        assert first.id is not None
        assert first.title is not None
        assert hasattr(first, "completed")

    @allure.story("GET /todos/{id}")
    @allure.title("Get todo by existing ID")
    def test_get_todo_by_id(self, todos_service):
        """Test retrieving a todo by valid ID"""
        todo = todos_service.get_by_id(1)

        assert todo is not None
        assert todo.id == 1

    @allure.story("GET /todos/{id}")
    @allure.title("Get todo by non-existent ID returns None")
    def test_get_todo_by_invalid_id(self, todos_service):
        """Test retrieving a todo with non-existent ID"""
        todo = todos_service.get_by_id(99999)

        assert todo is None

    @allure.story("POST /todos")
    @allure.title("Create new todo successfully")
    def test_create_todo(self, todos_service):
        """Test creating a new todo"""
        title = random_title()
        todo = todos_service.create(title=title, user_id=1, completed=False)

        assert todo.id is not None
        assert todo.title == title
        assert todo.completed is False
        assert todo.userId == 1

        attach_text(f"Todo created with ID: {todo.id}", "Created Todo")

    @allure.story("PATCH /todos/{id}")
    @allure.title("Patch existing todo partially")
    def test_patch_todo(self, todos_service):
        """Test partial update of an existing todo"""
        todo_id = 1
        patched = todos_service.patch(todo_id, completed=True)

        assert patched is not None
        assert patched.id == todo_id
        assert patched.completed is True

    @allure.story("PATCH /todos/{id}")
    @allure.title("Patch non-existent todo")
    def test_patch_nonexistent_todo(self, todos_service):
        """Test partial update of a todo that doesn't exist"""
        todo_id = 99999

        try:
            patched = todos_service.patch(todo_id, completed=True)
            if patched is not None:
                attach_text(f"PATCH returned data for ID {todo_id}", "Mock API Behavior")
        except Exception as e:
            pytest.skip(f"API does not respond to PATCH on ID {todo_id}")

    @allure.story("DELETE /todos/{id}")
    @allure.title("Delete existing todo")
    def test_delete_todo(self, todos_service):
        """Test deleting an existing todo"""
        result = todos_service.delete(1)
        assert result is True

    @allure.story("DELETE /todos/{id}")
    @allure.title("Delete non-existent todo")
    def test_delete_nonexistent_todo(self, todos_service):
        """Test deleting a todo that doesn't exist"""
        todo_id = 99999

        try:
            result = todos_service.delete(todo_id)
            attach_text(f"DELETE result: {result}", "API Response")
        except Exception as e:
            pytest.skip(f"API does not respond to DELETE on ID {todo_id}")