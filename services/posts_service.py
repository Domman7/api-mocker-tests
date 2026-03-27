"""Posts service for /posts endpoints"""

from typing import List, Dict, Any, Optional, Tuple
import allure

from services.base_service import BaseService
from models.post import Post


class PostsService(BaseService):
    """Service for posts API operations"""

    @allure.step("Get all posts with pagination")
    def get_all(
        self,
        page: int = 1,
        limit: int = 10,
        **params
    ) -> Tuple[List[Post], Dict[str, Any]]:
        """Get all posts with pagination

        Args:
            page: Page number (1-indexed)
            limit: Number of items per page
            **params: Additional query parameters

        Returns:
            Tuple of (list of posts, pagination info)
        """
        params['_page'] = page
        params['_limit'] = limit

        response = self.client.get('/posts', params=params)
        self._validate_status(response, 200)

        posts_data = self._extract_data(response)
        pagination = self._extract_pagination(response)

        if not isinstance(posts_data, list):
            posts_data = [posts_data] if posts_data else []

        posts = [Post(**post) for post in posts_data]
        return posts, pagination

    @allure.step("Get post by ID")
    def get_by_id(self, post_id: int) -> Optional[Post]:
        """Get post by ID

        Args:
            post_id: Post identifier

        Returns:
            Post object or None if not found
        """
        response = self.client.get(f'/posts/{post_id}')

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        post_data = self._extract_data(response)
        return Post(**post_data)

    @allure.step("Create new post")
    def create(self, title: str, body: str, user_id: int = 1) -> Post:
        """Create a new post

        Args:
            title: Post title
            body: Post content
            user_id: ID of the author

        Returns:
            Created Post object
        """
        post_data = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = self.client.post('/posts', json=post_data)
        self._validate_status(response, 201)

        created_data = self._extract_data(response)
        return Post(**created_data)

    @allure.step("Update post (full)")
    def update(self, post_id: int, title: str, body: str, user_id: int) -> Optional[Post]:
        """Fully update a post

        Args:
            post_id: Post identifier
            title: New title
            body: New content
            user_id: New author ID

        Returns:
            Updated Post object or None if not found
        """
        post_data = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = self.client.put(f'/posts/{post_id}', json=post_data)

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        updated_data = self._extract_data(response)
        return Post(**updated_data)

    @allure.step("Patch post (partial)")
    def patch(self, post_id: int, **kwargs) -> Optional[Post]:
        """Partially update a post

        Args:
            post_id: Post identifier
            **kwargs: Fields to update (title, body, userId)

        Returns:
            Updated Post object or None if not found
        """
        response = self.client.patch(f'/posts/{post_id}', json=kwargs)

        if response.status_code == 404:
            return None

        self._validate_status(response, 200)
        updated_data = self._extract_data(response)
        return Post(**updated_data)

    @allure.step("Delete post")
    def delete(self, post_id: int) -> bool:
        """Delete a post

        Args:
            post_id: Post identifier

        Returns:
            True if deleted, False if not found
        """
        response = self.client.delete(f'/posts/{post_id}')

        if response.status_code == 404:
            return False

        self._validate_status(response, 200)
        return True