from fastapi import APIRouter, Depends, HTTPException
from utils import user as utilsUser
from schemas.user import UserCreate, UserUpdate, UserResponse

router = APIRouter(
    prefix="/user",
    tags=["user"],
    responses={404: {"description": "Not found"}},
)

@router.get("/all", response_model=list[UserResponse])
def list_users():
    """List all users"""
    return utilsUser.get_all_users()

@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    # Simulate fetching user data from a database
    requiredUser = utilsUser.get_user(user_id)
    if requiredUser is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    return requiredUser
    

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(user: UserCreate):
    existing_user = utilsUser.get_user_by_email(user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = utilsUser.create_user(user)
    if not new_user:
        raise HTTPException(status_code=500, detail="Failed to create user")
    
    return new_user

@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: int, user_update: UserUpdate):
    # Simulate updating user data in a database
    return utilsUser.update_user(user_id, user_update)
    

@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int):
    # Simulate deleting a user from a database
    if utilsUser.get_user(user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    utilsUser.delete_user(user_id)
    
    if utilsUser.get_user(user_id) is not None:
        raise HTTPException(status_code=500, detail="Failed to delete user")
    else:
        return "User deleted successfully"
    
    

