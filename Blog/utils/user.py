from core.db import get_db
from models.user import User
from schemas.user import UserCreate, UserUpdate
# from passlib.context import CryptContext
from typing import Optional, List

# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# def hash_password(password: str) -> str:
#     return pwd_context.hash(password)

# def verify_password(plain_password: str, hashed_password: str) -> bool:
#     return pwd_context.verify(plain_password, hashed_password)

def create_user(user: UserCreate) -> Optional[User]:
    """Create a new user"""
    with get_db() as conn:
        cursor = conn.cursor()
        # password_hash = hash_password(user.password)
        
        
        cursor.execute('''
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        ''', (user.username, user.email, user.password))
        
        user_id = cursor.lastrowid
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        return User.from_db_row(row) if row else None

def get_user(user_id: int) -> Optional[User]:
    """Get user by ID"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        return User.from_db_row(row) if row else None

def get_user_by_email(email: str) -> Optional[User]:
    """Get user by email"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
        row = cursor.fetchone()
        return User.from_db_row(row) if row else None

def get_all_users() -> List[User]:
    """Get all users"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users')
        rows = cursor.fetchall()
        return [User.from_db_row(row) for row in rows]

def update_user(user_id: int, user_update: UserUpdate) -> Optional[User]:
    """Update user"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        update_data = user_update.model_dump(exclude_unset=True)
        if not update_data:
            return get_user(user_id)
        
        set_clause = ', '.join([f"{k} = ?" for k in update_data.keys()])
        values = list(update_data.values())
        values.append(user_id)
        cursor.execute(f'''
            UPDATE users 
            SET {set_clause}, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', values)
        conn.commit()
        return get_user(user_id)

def delete_user(user_id: int) -> bool:
    """Delete user"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('DELETE FROM users WHERE id = ?', (user_id,))
        return cursor.rowcount > 0