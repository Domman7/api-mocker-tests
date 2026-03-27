"""Health check tests to verify API connection"""

import allure
import pytest


@allure.feature("Health Check")
class TestHealthCheck:
    """Tests to verify API connectivity"""

    @allure.story("API Connection")
    @allure.title("Check if API is reachable")
    def test_api_connection(self, api_client):
        """Test basic API connectivity"""
        with allure.step("Make a simple GET request"):
            response = api_client.get('/posts/1')

        with allure.step("Verify response"):
            assert response.status_code == 200
            data = response.json()
            assert data['id'] == 1
            assert 'title' in data

    @allure.story("API Connection")
    @allure.title("Check users endpoint")
    def test_users_endpoint(self, api_client):
        """Test users endpoint connectivity"""
        with allure.step("Get users"):
            response = api_client.get('/users')

        with allure.step("Verify response"):
            assert response.status_code == 200
            users = response.json()
            assert len(users) > 0