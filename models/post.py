"""Post model with Pydantic"""

from typing import Optional
from pydantic import BaseModel, ConfigDict


class Post(BaseModel):
    """Post entity"""
    id: Optional[int] = None
    title: Optional[str] = None
    body: Optional[str] = None
    userId: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")