from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List
from core.db import get_db
from schemas.blog import blogCreate, blogResponse, blogUpdate
from models.blog import Blog
from utils import blog as blog_utils


router = APIRouter(
    prefix="/blog",
    tags=["blog"],
    responses={404: {"description": "Not found"}},
)

@router.get("/all", response_model=List[blogResponse])
async def list_blogs():
    return blog_utils.get_all_blogs()
    

@router.post("/", response_model=blogResponse, status_code=status.HTTP_201_CREATED)
async def create_blog(blog: blogCreate, author_id):
    created_blog = blog_utils.create_blog(blog, author_id)
    if not created_blog:
        raise HTTPException(status_code=400, detail="Blog creation failed")
    return created_blog

@router.get("/{blog_id}", response_model=blogResponse)
async def get_blog(blog_id: int):
    blog = blog_utils.get_blog(blog_id)
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog

@router.put("/{blog_id}", response_model=blogResponse)
async def update_blog(blog_id: int, blog_update: blogUpdate):
    return blog_utils.update_blog(blog_id, blog_update)
     

@router.delete("/{blog_id}")
async def delete_blog(blog_id: int):
    blog_utils.delete_blog(blog_id)
    return {"detail": "Blog deleted successfully"}


