from fastapi import FastAPI, APIRouter, Depends, HTTPException

from api.endpoints.blog import blog
from api.endpoints.user import user
from core.db import init_db
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    init_db()
    yield
    # Shutdown code (if needed)
    
app = FastAPI(lifespan=lifespan)

app.include_router(blog.router)
app.include_router(user.router)


@app.get("/")
async def root():
    return {"message": "Hello Bigger Applications!"}
