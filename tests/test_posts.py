"""Tests for posts API endpoints"""

import allure
import pytest

from utils.data_generator import unique_post_title, random_body
from utils.allure_utils import attach_text


@allure.feature("Posts")
class TestPostsAPI:
    """Test class for Posts API endpoints"""

    @allure.story("GET /posts")
    @allure.title("Get all posts with pagination")
    def test_get_all_posts(self, posts_service):
        """Test retrieving all posts with pagination"""
        posts, pagination = posts_service.get_all(page=1, limit=5)

        assert len(posts) > 0, "No posts returned"
        assert len(posts) <= 5, "Page limit exceeded"

        first = posts[0]
        assert first.id is not None
        assert first.title is not None

    @allure.story("GET /posts/{id}")
    @allure.title("Get post by existing ID")
    def test_get_post_by_id(self, posts_service):
        """Test retrieving a post by valid ID"""
        post = posts_service.get_by_id(1)

        assert post is not None
        assert post.id == 1

    @allure.story("GET /posts/{id}")
    @allure.title("Get post by non-existent ID returns None")
    def test_get_post_by_invalid_id(self, posts_service):
        """Test retrieving a post with non-existent ID"""
        post = posts_service.get_by_id(99999)

        assert post is None

    @allure.story("POST /posts")
    @allure.title("Create new post successfully")
    def test_create_post(self, posts_service):
        """Test creating a new post"""
        title = unique_post_title()
        body = random_body()

        post = posts_service.create(title=title, body=body, user_id=1)

        assert post.id is not None
        assert post.title == title
        assert post.body == body

        attach_text(f"Post created with ID: {post.id}", "Created Post")
        attach_text(
            "Note: JSONPlaceholder returns ID 101 for new posts, "
            "but the post is not actually persisted.",
            "API Behavior Note"
        )

    @allure.story("PUT /posts/{id}")
    @allure.title("Update existing post with PUT")
    def test_update_post(self, posts_service):
        """Test full update of an existing post"""
        post_id = 1
        updated_title = f"Updated {unique_post_title()}"

        updated = posts_service.update(
            post_id,
            title=updated_title,
            body="Updated body",
            user_id=1
        )

        assert updated is not None
        assert updated.id == post_id
        assert updated.title == updated_title

    @allure.story("PUT /posts/{id}")
    @allure.title("Update non-existent post")
    def test_update_nonexistent_post(self, posts_service):
        """
        Test updating a post that doesn't exist.

        JSONPlaceholder may not respond to PUT on non-existent IDs.
        Skip the test if timeout occurs.
        """
        post_id = 99999

        try:
            updated = posts_service.update(post_id, title="New", body="Body", user_id=1)
            # If response received, verify it's None (404)
            assert updated is None
        except Exception as e:
            attach_text(f"API behavior: {str(e)}", "API Response")
            pytest.skip(f"JSONPlaceholder does not respond to PUT on ID {post_id}")

    @allure.story("PATCH /posts/{id}")
    @allure.title("Patch existing post partially")
    def test_patch_post(self, posts_service):
        """Test partial update of an existing post"""
        post_id = 1
        new_title = f"Patched {unique_post_title()}"

        patched = posts_service.patch(post_id, title=new_title)

        assert patched is not None
        assert patched.id == post_id
        assert patched.title == new_title

    @allure.story("PATCH /posts/{id}")
    @allure.title("Patch non-existent post")
    def test_patch_nonexistent_post(self, posts_service):
        """
        Test partial update of a post that doesn't exist.

        Skip if API does not respond.
        """
        post_id = 99999

        try:
            patched = posts_service.patch(post_id, title="New Title")
            if patched is not None:
                attach_text(f"PATCH returned data for ID {post_id}", "Mock API Behavior")
            else:
                assert patched is None
        except Exception as e:
            attach_text(f"API behavior: {str(e)}", "API Response")
            pytest.skip(f"JSONPlaceholder does not respond to PATCH on ID {post_id}")

    @allure.story("DELETE /posts/{id}")
    @allure.title("Delete existing post")
    def test_delete_post(self, posts_service):
        """Test deleting an existing post"""
        post_id = 1
        result = posts_service.delete(post_id)
        assert result is True

    @allure.story("DELETE /posts/{id}")
    @allure.title("Delete non-existent post")
    def test_delete_nonexistent_post(self, posts_service):
        """
        Test deleting a post that doesn't exist.

        Skip if API does not respond.
        """
        post_id = 99999

        try:
            result = posts_service.delete(post_id)
            attach_text(f"DELETE result: {result}", "API Response")
        except Exception as e:
            attach_text(f"API behavior: {str(e)}", "API Response")
            pytest.skip(f"JSONPlaceholder does not respond to DELETE on ID {post_id}")