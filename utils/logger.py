"""Logging configuration"""

import logging
import sys
from pathlib import Path


class ThreadSafeLogger:
    """Thread-safe logger wrapper"""

    _loggers = {}

    @classmethod
    def get_logger(cls, name: str = "api_tests") -> logging.Logger:
        """Get or create a logger instance

        Args:
            name: Logger name

        Returns:
            Logger instance
        """
        if name not in cls._loggers:
            logger = logging.getLogger(name)
            logger.setLevel(logging.DEBUG)

            # Only add handlers if they don't exist
            if not logger.handlers:
                # Console handler
                console_handler = logging.StreamHandler(sys.stdout)
                console_handler.setLevel(logging.INFO)
                console_formatter = logging.Formatter(
                    '%(asctime)s [%(levelname)s] %(message)s',
                    datefmt='%H:%M:%S'
                )
                console_handler.setFormatter(console_formatter)
                logger.addHandler(console_handler)

                # File handler
                log_path = Path("logs")
                log_path.mkdir(exist_ok=True)
                file_handler = logging.FileHandler(
                    log_path / "api_tests.log",
                    encoding='utf-8'
                )
                file_handler.setLevel(logging.DEBUG)
                file_formatter = logging.Formatter(
                    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt='%Y-%m-%d %H:%M:%S'
                )
                file_handler.setFormatter(file_formatter)
                logger.addHandler(file_handler)

            cls._loggers[name] = logger

        return cls._loggers[name]


def setup_logger(name: str = "api_tests", log_file: str = None) -> logging.Logger:
    """Setup logger (backward compatibility)

    Args:
        name: Logger name
        log_file: Path to log file (ignored, kept for compatibility)

    Returns:
        Logger instance
    """
    return ThreadSafeLogger.get_logger(name)


def get_logger(name: str = None) -> logging.Logger:
    """Get logger instance

    Args:
        name: Logger name (optional)

    Returns:
        Logger instance
    """
    logger_name = f"api_tests.{name}" if name else "api_tests"
    return ThreadSafeLogger.get_logger(logger_name)


# Default logger
logger = get_logger()