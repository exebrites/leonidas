from fastapi import APIRouter
from pydantic import BaseModel


router  = APIRouter(prefix="/users", tags=["users"])
#esquemas de pydantic para la validación de datos
class UserCreate(BaseModel):
    username: str
    password: str

#endpoint to create a new user
@router.post("/users")
async def create_user(user: UserCreate):
    """
    Create a new user.
    """
    # Logic to create a new user
    return {"message": "User created successfully", "user": user}   