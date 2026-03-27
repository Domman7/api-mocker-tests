"""HTTP client with retry mechanism and proxy support"""

import time
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from config.settings import config
from utils.logger import get_logger


class APIClient:
    """API client for making HTTP requests with retry and proxy support"""

    def __init__(self):
        self.base_url = config.base_url.rstrip('/')
        self.timeout = config.timeout
        self.session = requests.Session()
        self.last_response = None
        self.logger = get_logger("APIClient")

        self._setup_retries()
        self._setup_proxy()
        self._setup_headers()

    def _setup_retries(self) -> None:
        """Configure retry strategy"""
        retry_strategy = Retry(
            total=config.max_retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
            raise_on_status=False
        )
        adapter = HTTPAdapter(
            max_retries=retry_strategy,
            pool_connections=10,
            pool_maxsize=20
        )
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def _setup_proxy(self) -> None:
        """Configure proxy if enabled"""
        if config.proxy_url:
            proxies = {
                'http': config.proxy_url,
                'https': config.proxy_url
            }
            self.session.proxies.update(proxies)
            self.logger.info(f"Proxy configured: {config.proxy_url}")

    def _setup_headers(self) -> None:
        """Set default headers"""
        self.session.headers.update({
            'User-Agent': 'ApiMocker-Test-Framework/1.0',
            'Accept': 'application/json',
            'Content-Type': 'application/json',
        })

    def request(self, method: str, endpoint: str, **kwargs) -> requests.Response:
        """Execute HTTP request with logging and error handling"""
        url = f"{self.base_url}{endpoint}"

        # Set delay
        if 'timeout' not in kwargs:
            kwargs['timeout'] = self.timeout

        self.logger.info(f"Request: {method} {url}")
        if 'params' in kwargs and kwargs['params']:
            self.logger.debug(f"Params: {kwargs['params']}")
        if 'json' in kwargs and kwargs['json']:
            self.logger.debug(f"Body: {kwargs['json']}")

        try:
            start_time = time.time()
            response = self.session.request(method, url, **kwargs)
            elapsed_ms = (time.time() - start_time) * 1000

            self.last_response = response
            self.logger.info(f"Response: {response.status_code} ({elapsed_ms:.2f}ms)")

            if response.status_code >= 400:
                try:
                    error_data = response.json()
                    self.logger.error(f"Error response: {error_data}")
                except Exception:
                    if response.text:
                        self.logger.error(f"Error response: {response.text[:500]}")

            return response

        except requests.exceptions.Timeout as e:
            self.logger.error(f"Request timeout after {self.timeout}s: {e}")
            raise
        except requests.exceptions.ConnectionError as e:
            self.logger.error(f"Connection error: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Request failed: {e}")
            raise

    def get(self, endpoint: str, **kwargs) -> requests.Response:
        """Execute GET request"""
        return self.request('GET', endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> requests.Response:
        """Execute POST request"""
        return self.request('POST', endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> requests.Response:
        """Execute PUT request"""
        return self.request('PUT', endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs) -> requests.Response:
        """Execute PATCH request"""
        return self.request('PATCH', endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> requests.Response:
        """Execute DELETE request"""
        return self.request('DELETE', endpoint, **kwargs)