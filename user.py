from fastapi import APIRouter, status, Depends, HTTPException
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session, Mapped, mapped_column
from typing import Annotated
from database import get_db, Base
from sqlalchemy import select
from seguridad import hashear_password
from fastapi.responses import JSONResponse

router  = APIRouter(prefix="/users", tags=["users"])

# modelo de usuario para la base de datos
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] 

#esquemas de pydantic para la validación de datos
class UserCreate(BaseModel):
    username: str = Field(str, min_length=3, max_length=50),
    password: str = Field(str, min_length=8)

    @field_validator("username")
    @classmethod
    def validar_username(cls, value: str) -> str:
        username = value.strip()
        if username is None:
            raise ValueError("El nombre de usuario no puede estar vacío")
        return username

class UserResponse(BaseModel):
    id: int
    username: str


#endpoint to create a new user
@router.post("/users", response_model=UserResponse, status_code = status.HTTP_201_CREATED)
async def create_user(
    sesion : Annotated[Session, Depends(get_db)],
    user: UserCreate
    ):
    """
    Create a new user.
    """
    # Logic to create a new user

    #validar username unico en db
    consulta = select(User).where(User.username == user.username)
    user_db = sesion.scalars(consulta).first()
    if user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El nombre de usuario ya existe")

    #crear nuevo usuario
    nuevo_usuario = User(username=user.username, password=hashear_password(user.password))
    sesion.add(nuevo_usuario)
    sesion.commit()
    sesion.refresh(nuevo_usuario)

    return   {"id": nuevo_usuario.id, "username": nuevo_usuario.username}