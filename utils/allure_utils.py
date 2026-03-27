"""Allure reporting utilities"""

import json
import allure
from typing import Optional, Any


def attach_response(response) -> None:
    """Attach request and response data to Allure report

    Args:
        response: requests.Response object
    """
    if response is None:
        return

    request = response.request

    # Attach request URL and method
    allure.attach(
        f"{request.method} {request.url}",
        name="Request URL",
        attachment_type=allure.attachment_type.TEXT
    )

    # Attach request headers
    if request.headers:
        allure.attach(
            json.dumps(dict(request.headers), indent=2, ensure_ascii=False),
            name="Request Headers",
            attachment_type=allure.attachment_type.JSON
        )

    # Attach request body
    if request.body:
        try:
            body = json.loads(request.body)
            allure.attach(
                json.dumps(body, indent=2, ensure_ascii=False),
                name="Request Body",
                attachment_type=allure.attachment_type.JSON
            )
        except (json.JSONDecodeError, TypeError):
            allure.attach(
                str(request.body),
                name="Request Body",
                attachment_type=allure.attachment_type.TEXT
            )

    # Attach response status
    allure.attach(
        str(response.status_code),
        name="Response Status",
        attachment_type=allure.attachment_type.TEXT
    )

    # Attach response headers
    if response.headers:
        allure.attach(
            json.dumps(dict(response.headers), indent=2, ensure_ascii=False),
            name="Response Headers",
            attachment_type=allure.attachment_type.JSON
        )

    # Attach response body
    try:
        response_body = response.json()
        allure.attach(
            json.dumps(response_body, indent=2, ensure_ascii=False),
            name="Response Body",
            attachment_type=allure.attachment_type.JSON
        )
    except (json.JSONDecodeError, ValueError):
        if response.text:
            allure.attach(
                response.text[:1000],
                name="Response Body",
                attachment_type=allure.attachment_type.TEXT
            )


def attach_text(text: str, name: str = "Info") -> None:
    """Attach text to Allure report

    Args:
        text: Text content
        name: Attachment name
    """
    allure.attach(text, name=name, attachment_type=allure.attachment_type.TEXT)


def attach_json(data: dict, name: str = "JSON Data") -> None:
    """Attach JSON data to Allure report

    Args:
        data: JSON-serializable data
        name: Attachment name
    """
    allure.attach(
        json.dumps(data, indent=2, ensure_ascii=False),
        name=name,
        attachment_type=allure.attachment_type.JSON
    )