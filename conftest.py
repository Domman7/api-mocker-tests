"""Pytest fixtures and hooks"""

import os
import pytest
import threading
from pathlib import Path

from clients.api_client import APIClient
from services.posts_service import PostsService
from services.users_service import UsersService
from services.comments_service import CommentsService
from services.todos_service import TodosService
from utils.data_generator import (
    random_string,
    random_email,
    unique_username,
    unique_post_title,
    random_body,
    random_int
)
from utils.logger import get_logger

# Global lock for Allure environment file
_allure_lock = threading.Lock()
_allure_env_created = False

logger = get_logger("conftest")


@pytest.fixture(scope="session")
def api_client() -> APIClient:
    """Create API client fixture"""
    client = APIClient()
    logger.info(f"API Client initialized with base URL: {client.base_url}")
    return client


@pytest.fixture(scope="function")
def posts_service(api_client) -> PostsService:
    """Create posts service fixture"""
    return PostsService(api_client)


@pytest.fixture(scope="function")
def users_service(api_client) -> UsersService:
    """Create users service fixture"""
    return UsersService(api_client)


@pytest.fixture(scope="function")
def comments_service(api_client) -> CommentsService:
    """Create comments service fixture"""
    return CommentsService(api_client)


@pytest.fixture(scope="function")
def todos_service(api_client) -> TodosService:
    """Create todos service fixture"""
    return TodosService(api_client)


@pytest.fixture(scope="function")
def test_user_data() -> dict:
    """Generate test user data"""
    username = unique_username()
    return {
        "name": f"Test User {random_string(5)}",
        "username": username,
        "email": random_email(),
        "phone": f"+1-{random_int(100, 999)}-{random_int(100, 999)}-{random_int(1000, 9999)}",
        "website": f"{username}.example.com"
    }


@pytest.fixture(scope="function")
def test_post_data() -> dict:
    """Generate test post data"""
    return {
        "title": unique_post_title(),
        "body": random_body(),
        "userId": 1
    }


@pytest.fixture(scope="function")
def test_comment_data() -> dict:
    """Generate test comment data"""
    return {
        "name": f"Commenter {random_string(5)}",
        "email": random_email(),
        "body": f"Test comment body {random_string(10)}",
        "postId": 1
    }


@pytest.fixture(scope="function")
def test_todo_data() -> dict:
    """Generate test todo data"""
    return {
        "title": f"Todo {unique_post_title()}",
        "completed": False,
        "userId": 1
    }


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Add attachments to Allure report on test failure"""
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # Get client from fixtures if available
        client = item.funcargs.get("api_client")
        if client and hasattr(client, "last_response"):
            from utils.allure_utils import attach_response
            attach_response(client.last_response)

        logger.error(f"Test failed: {item.name}")


def pytest_sessionstart(session):
    """Create Allure environment file (thread-safe)"""
    global _allure_env_created

    with _allure_lock:
        if _allure_env_created:
            return

        allure_dir = Path("allure-results")
        allure_dir.mkdir(exist_ok=True)

        env_file = allure_dir / "environment.properties"
        try:
            with open(env_file, "w", encoding="utf-8") as f:
                f.write(f"Base_URL={os.getenv('BASE_URL', 'https://apimocker.com')}\n")
                f.write(f"Python_Version={__import__('platform').python_version()}\n")
                f.write(f"Test_Environment={os.getenv('TEST_ENV', 'production')}\n")
                f.write(f"Test_Date={__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Operating_System={__import__('platform').system()} {__import__('platform').release()}\n")

            _allure_env_created = True
            logger.info(f"Allure environment file created at {env_file}")
        except Exception as e:
            logger.warning(f"Could not create environment file: {e}")