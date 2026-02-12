from core.db import get_db
from models.blog import Blog
from schemas.blog import blogCreate, blogUpdate
from typing import Optional, List

def create_blog(blog: blogCreate, author_id: int) -> Optional[Blog]:
    """Create a new blog"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO blogs (title, content, author_id)
            VALUES (?, ?, ?)
        ''', (blog.title, blog.content, author_id))
        
        blog_id = cursor.lastrowid
        cursor.execute('SELECT * FROM blogs WHERE id = ?', (blog_id,))
        row = cursor.fetchone()
        return Blog.from_db_row(row) if row else None

def get_blog(blog_id: int) -> Optional[Blog]:
    """Get blog by ID"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM blogs WHERE id = ?', (blog_id,))
        row = cursor.fetchone()
        return Blog.from_db_row(row) if row else None

def get_all_blogs() -> List[Blog]:
    """Get all blogs"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM blogs ORDER BY created_at DESC')
        rows = cursor.fetchall()
        return [Blog.from_db_row(row) for row in rows]

def get_blogs_by_author(author_id: int) -> List[Blog]:
    """Get all blogs by a specific author"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM blogs 
            WHERE author_id = ? 
            ORDER BY created_at DESC
        ''', (author_id,))
        rows = cursor.fetchall()
        return [Blog.from_db_row(row) for row in rows]

def update_blog(blog_id: int, blog_update: blogUpdate) -> Optional[Blog]:
    """Update blog"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        update_data = blog_update.model_dump(exclude_unset=True)
        if not update_data:
            return get_blog(blog_id)
        
        # update_data['updated_at'] = 'datetime("now")'
        
        set_clause = ', '.join([f"{k} = ?" for k in update_data.keys()])
        values = list(update_data.values())
        values.append(blog_id)
        
        cursor.execute(f'''
            UPDATE blogs 
            SET {set_clause}, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', values)
        
        return get_blog(blog_id)

def delete_blog(blog_id: int) -> bool:
    """Delete blog"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM blogs WHERE id = ?', (blog_id,))
        return cursor.rowcount > 0