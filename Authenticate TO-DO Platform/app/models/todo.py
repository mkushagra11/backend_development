from typing import Optional

from pydantic import BaseModel, Field


class CreateToDo(BaseModel):
    content: str = Field(..., max_length=500, min_length=5)
    is_completed: bool = False


class UpdateToDo(BaseModel):
    content: Optional[str] = Field(None, max_length=500, min_length=5)
    is_completed: Optional[bool] = None
