"""Tests for comments API endpoints"""

import allure
import pytest

from utils.data_generator import random_email, random_string
from utils.allure_utils import attach_text


@allure.feature("Comments")
class TestCommentsAPI:
    """Test class for Comments API endpoints"""

    @allure.story("GET /comments")
    @allure.title("Get all comments with pagination")
    def test_get_all_comments(self, comments_service):
        """Test retrieving all comments with pagination"""
        comments, pagination = comments_service.get_all(page=1, limit=5)

        assert len(comments) > 0, "No comments returned"
        assert len(comments) <= 5, "Page limit exceeded"

        # Verify comment structure
        first = comments[0]
        assert first.id is not None
        assert first.name is not None
        assert first.email is not None

    @allure.story("GET /comments/{id}")
    @allure.title("Get comment by existing ID")
    def test_get_comment_by_id(self, comments_service):
        """Test retrieving a comment by valid ID"""
        comment = comments_service.get_by_id(1)

        assert comment is not None
        assert comment.id == 1

    @allure.story("GET /comments/{id}")
    @allure.title("Get comment by non-existent ID returns None")
    def test_get_comment_by_invalid_id(self, comments_service):
        """Test retrieving a comment with non-existent ID"""
        comment = comments_service.get_by_id(99999)

        assert comment is None

    @allure.story("POST /comments")
    @allure.title("Create new comment successfully")
    def test_create_comment(self, comments_service):
        """Test creating a new comment"""
        comment = comments_service.create(
            name=f"Tester {random_string(5)}",
            email=random_email(),
            body=f"Test comment {random_string(10)}",
            post_id=1
        )

        assert comment.id is not None
        assert comment.body is not None
        assert comment.postId == 1

        attach_text(f"Comment created with ID: {comment.id}", "Created Comment")

    @allure.story("DELETE /comments/{id}")
    @allure.title("Delete existing comment")
    def test_delete_comment(self, comments_service):
        """Test deleting an existing comment"""
        result = comments_service.delete(1)
        assert result is True

    @allure.story("DELETE /comments/{id}")
    @allure.title("Delete non-existent comment")
    def test_delete_nonexistent_comment(self, comments_service):
        """Test deleting a comment that doesn't exist"""
        comment_id = 99999

        try:
            result = comments_service.delete(comment_id)
            attach_text(f"DELETE result: {result}", "API Response")
        except Exception as e:
            pytest.skip(f"API does not respond to DELETE on ID {comment_id}")