"""Todos service for /todos endpoints"""

from typing import List, Dict, Any, Optional, Tuple
import allure

from services.base_service import BaseService
from models.todo import Todo


class TodosService(BaseService):
    """Service for todos API operations"""

    @allure.step("Get all todos with pagination")
    def get_all(
        self,
        page: int = 1,
        limit: int = 10,
        **params
    ) -> Tuple[List[Todo], Dict[str, Any]]:
        """Get all todos with pagination"""
        params['_page'] = page
        params['_limit'] = limit

        response = self.client.get('/todos', params=params)
        self._validate_status(response, 200)

        todos_data = self._extract_data(response)
        pagination = self._extract_pagination(response)

        if not isinstance(todos_data, list):
            todos_data = [todos_data] if todos_data else []

        todos = [Todo(**todo) for todo in todos_data]
        return todos, pagination

    @allure.step("Get todo by ID")
    def get_by_id(self, todo_id: int) -> Optional[Todo]:
        """Get todo by ID"""
        response = self.client.get(f'/todos/{todo_id}')

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        todo_data = self._extract_data(response)
        return Todo(**todo_data)

    @allure.step("Create new todo")
    def create(self, title: str, user_id: int, completed: bool = False) -> Todo:
        """Create a new todo"""
        todo_data = {
            "title": title,
            "userId": user_id,
            "completed": completed
        }
        response = self.client.post('/todos', json=todo_data)
        self._validate_status(response, 201)

        created_data = self._extract_data(response)
        return Todo(**created_data)

    @allure.step("Patch todo (partial)")
    def patch(self, todo_id: int, **kwargs) -> Optional[Todo]:
        """Partially update a todo"""
        response = self.client.patch(f'/todos/{todo_id}', json=kwargs)

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        updated_data = self._extract_data(response)
        return Todo(**updated_data)

    @allure.step("Delete todo")
    def delete(self, todo_id: int) -> bool:
        """Delete a todo"""
        response = self.client.delete(f'/todos/{todo_id}')

        if response.status_code == 404:
            return False

        self._validate_status(response, 200)
        return True