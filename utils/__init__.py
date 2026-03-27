"""Utility modules"""
from utils.logger import setup_logger, get_logger
from utils.data_generator import (
    random_string,
    random_email,
    random_int,
    random_bool,
    random_title,
    random_body,
    unique_username,
    unique_post_title
)
from utils.allure_utils import attach_response, attach_text, attach_json

__all__ = [
    "setup_logger",
    "get_logger",
    "random_string",
    "random_email",
    "random_int",
    "random_bool",
    "random_title",
    "random_body",
    "unique_username",
    "unique_post_title",
    "attach_response",
    "attach_text",
    "attach_json"
]