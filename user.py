from fastapi import APIRouter, status
from pydantic import BaseModel


router  = APIRouter(prefix="/users", tags=["users"])
#esquemas de pydantic para la validación de datos
class UserCreate(BaseModel):
    username: str
    password: str

#endpoint to create a new user
@router.post("/users", status_code = status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """
    Create a new user.
    """
    # Logic to create a new user
    return {"message": "User created successfully", "user": user}   