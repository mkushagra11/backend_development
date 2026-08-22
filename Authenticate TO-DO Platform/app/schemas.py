from typing import Optional

from pydantic import BaseModel
"""# id: int
    # email: str
    # is_active: bool
    # is_superuser: bool
    # """
class PostCreate(BaseModel):
    title: str
    content:str

class QueryParams(BaseModel):
    name: str
    age: Optional[int] = None
    mobile: Optional[int] = None
