"""API configuration settings"""

import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class ApiConfig:
    """API Configuration"""
    #base_url: str = "https://apimocker.com"
    base_url: str = "https://jsonplaceholder.typicode.com"
    timeout: int = 30
    max_retries: int = 3

    # Proxy configuration (optional)
    proxy_enabled: bool = False
    proxy_host: str = ""
    proxy_port: int = 1080
    proxy_type: str = "socks5"  # socks5 or http

    # Logging
    log_level: str = "INFO"
    log_file: str = "logs/api_tests.log"

    # Reporting
    allure_report_dir: str = "allure-results"

    @property
    def proxy_url(self) -> Optional[str]:
        """Get proxy URL if enabled"""
        if self.proxy_enabled and self.proxy_host:
            return f"{self.proxy_type}://{self.proxy_host}:{self.proxy_port}"
        return None


# Load from environment variables if present
def load_config_from_env() -> ApiConfig:
    """Load configuration from environment variables"""
    return ApiConfig(
        #base_url=os.getenv("BASE_URL", "https://apimocker.com"),
        base_url=os.getenv("BASE_URL", "https://jsonplaceholder.typicode.com"),
        timeout=int(os.getenv("API_TIMEOUT", "30")),
        max_retries=int(os.getenv("API_MAX_RETRIES", "3")),
        proxy_enabled=os.getenv("PROXY_ENABLED", "false").lower() == "true",
        proxy_host=os.getenv("PROXY_HOST", ""),
        proxy_port=int(os.getenv("PROXY_PORT", "1080")),
        proxy_type=os.getenv("PROXY_TYPE", "socks5"),
        log_level=os.getenv("LOG_LEVEL", "INFO"),
        log_file=os.getenv("LOG_FILE", "logs/api_tests.log"),
    )


config = load_config_from_env()