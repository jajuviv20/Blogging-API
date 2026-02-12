from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class blogBase(BaseModel):
    title: str
    content: str

class blogCreate(blogBase):
    pass

class blogUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

class blogResponse(blogBase):
    id: int
    author_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True