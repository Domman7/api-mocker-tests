"""Todo model with Pydantic"""

from typing import Optional
from pydantic import BaseModel, ConfigDict


class Todo(BaseModel):
    """Todo entity"""
    id: Optional[int] = None
    title: Optional[str] = None
    completed: Optional[bool] = False
    userId: Optional[int] = None

    model_config = ConfigDict(populate_by_name=True, extra="ignore")