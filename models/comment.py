"""Comment model with Pydantic"""

from typing import Optional
from pydantic import BaseModel, ConfigDict


class Comment(BaseModel):
    """Comment entity"""
    id: Optional[int] = None
    name: Optional[str] = None
    email: Optional[str] = None
    body: Optional[str] = None
    postId: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")