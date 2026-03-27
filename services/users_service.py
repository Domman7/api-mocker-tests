"""Users service for /users endpoints"""

from typing import List, Dict, Any, Optional, Tuple
import allure

from services.base_service import BaseService
from models.user import User


class UsersService(BaseService):
    """Service for users API operations"""

    @allure.step("Get all users with pagination")
    def get_all(
        self,
        page: int = 1,
        limit: int = 10,
        **params
    ) -> Tuple[List[User], Dict[str, Any]]:
        """Get all users with pagination"""
        params['_page'] = page
        params['_limit'] = limit

        response = self.client.get('/users', params=params)
        self._validate_status(response, 200)

        users_data = self._extract_data(response)
        pagination = self._extract_pagination(response)

        if not isinstance(users_data, list):
            users_data = [users_data] if users_data else []

        users = [User(**user) for user in users_data]
        return users, pagination

    @allure.step("Get user by ID")
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        response = self.client.get(f'/users/{user_id}')

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        user_data = self._extract_data(response)
        return User(**user_data)

    @allure.step("Create new user")
    def create(self, name: str, username: str, email: str, **kwargs) -> User:
        """Create a new user"""
        user_data = {
            "name": name,
            "username": username,
            "email": email,
            **kwargs
        }
        response = self.client.post('/users', json=user_data)
        self._validate_status(response, 201)

        created_data = self._extract_data(response)
        return User(**created_data)

    @allure.step("Update user (full)")
    def update(self, user_id: int, **kwargs) -> Optional[User]:
        """Fully update a user"""
        response = self.client.put(f'/users/{user_id}', json=kwargs)

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        updated_data = self._extract_data(response)
        return User(**updated_data)

    @allure.step("Patch user (partial)")
    def patch(self, user_id: int, **kwargs) -> Optional[User]:
        """Partially update a user"""
        response = self.client.patch(f'/users/{user_id}', json=kwargs)

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        updated_data = self._extract_data(response)
        return User(**updated_data)

    @allure.step("Delete user")
    def delete(self, user_id: int) -> bool:
        """Delete a user"""
        response = self.client.delete(f'/users/{user_id}')

        if response.status_code == 404:
            return False

        self._validate_status(response, 200)
        return True