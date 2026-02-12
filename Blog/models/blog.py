from datetime import datetime
from typing import Optional

class Blog:
    def __init__(self, id: Optional[int] = None, title: str = "",
                 content: str = "", author_id: int = 0,
                 created_at: Optional[datetime] = None,
                 updated_at: Optional[datetime] = None):
        self.id = id
        self.title = title
        self.content = content
        self.author_id = author_id
        self.created_at = created_at
        self.updated_at = updated_at
    
    @classmethod
    def from_db_row(cls, row):
        """Create blog instance from database row"""
        return cls(
            id=row['id'],
            title=row['title'],
            content=row['content'],
            author_id=row['author_id'],
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )