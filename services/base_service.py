"""Base service with common API methods"""

import logging
from typing import Any, Dict, Optional, Union, List
import allure

from clients.api_client import APIClient


class BaseService:
    """Base class for all API services"""

    def __init__(self, client: APIClient):
        self.client = client
        self.logger = logging.getLogger(__name__)

    @allure.step("Validate response status")
    def _validate_status(self, response, expected_status: int) -> None:
        """Validate response status code

        Args:
            response: requests.Response object
            expected_status: Expected HTTP status code

        Raises:
            AssertionError: If status code doesn't match
        """
        assert response.status_code == expected_status, \
            f"Expected status {expected_status}, got {response.status_code}"

    def _extract_data(self, response, key: str = 'data') -> Any:
        """Extract data from response

        Args:
            response: requests.Response object
            key: Key to extract from response JSON

        Returns:
            Extracted data or full response JSON
        """
        try:
            response_data = response.json()
            self.logger.debug(f"Response data: {response_data}")

            if isinstance(response_data, dict) and key in response_data:
                return response_data[key]
            return response_data
        except ValueError:
            return None

    def _extract_pagination(self, response) -> Dict[str, Any]:
        """Extract pagination info from response

        Args:
            response: requests.Response object

        Returns:
            Dict with pagination info
        """
        try:
            response_data = response.json()

            if isinstance(response_data, dict) and 'pagination' in response_data:
                return response_data['pagination']

            headers = response.headers
            pagination = {}

            if 'X-Total-Count' in headers:
                pagination['total'] = int(headers['X-Total-Count'])
            if 'X-Page' in headers:
                pagination['page'] = int(headers['X-Page'])
            if 'X-Limit' in headers:
                pagination['limit'] = int(headers['X-Limit'])

            return pagination

        except (ValueError, KeyError, TypeError):
            return {}