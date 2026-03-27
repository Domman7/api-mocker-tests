"""Comments service for /comments endpoints"""

from typing import List, Dict, Any, Optional, Tuple
import allure

from services.base_service import BaseService
from models.comment import Comment


class CommentsService(BaseService):
    """Service for comments API operations"""

    @allure.step("Get all comments with pagination")
    def get_all(
        self,
        page: int = 1,
        limit: int = 10,
        **params
    ) -> Tuple[List[Comment], Dict[str, Any]]:
        """Get all comments with pagination"""
        params['_page'] = page
        params['_limit'] = limit

        response = self.client.get('/comments', params=params)
        self._validate_status(response, 200)

        comments_data = self._extract_data(response)
        pagination = self._extract_pagination(response)

        if not isinstance(comments_data, list):
            comments_data = [comments_data] if comments_data else []

        comments = [Comment(**comment) for comment in comments_data]
        return comments, pagination

    @allure.step("Get comment by ID")
    def get_by_id(self, comment_id: int) -> Optional[Comment]:
        """Get comment by ID"""
        response = self.client.get(f'/comments/{comment_id}')

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        comment_data = self._extract_data(response)
        return Comment(**comment_data)

    @allure.step("Create new comment")
    def create(self, name: str, email: str, body: str, post_id: int) -> Comment:
        """Create a new comment"""
        comment_data = {
            "name": name,
            "email": email,
            "body": body,
            "postId": post_id
        }
        response = self.client.post('/comments', json=comment_data)
        self._validate_status(response, 201)

        created_data = self._extract_data(response)
        return Comment(**created_data)

    @allure.step("Delete comment")
    def delete(self, comment_id: int) -> bool:
        """Delete a comment"""
        response = self.client.delete(f'/comments/{comment_id}')

        if response.status_code == 404:
            return False

        self._validate_status(response, 200)
        return True