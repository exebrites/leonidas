from fastapi import APIRouter, status, Depends, HTTPException
from pydantic import BaseModel, Field, field_validator
from sqlalchemy.orm import Session, Mapped, mapped_column
from typing import Annotated
from database import get_db, Base
from sqlalchemy import select
from seguridad import hashear_password, verificar_password, crear_token_jwt
from fastapi.responses import JSONResponse
from models import User
from schemas import UserCreate, UserResponse
from fastapi.security import OAuth2PasswordRequestForm

router  = APIRouter(prefix="/users", tags=["users"])

#endpoint to create a new user
@router.post("/", response_model=UserResponse, status_code = status.HTTP_201_CREATED)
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

@router.post("/login", status_code = status.HTTP_200_OK)
async def login_user(
    sesion : Annotated[Session, Depends(get_db)],
    form: Annotated[OAuth2PasswordRequestForm, Depends()]
    ):
    """
    Login a user.
    """
    # Logic to login a user

    #validar username y password en db
    consulta = select(User).where(User.username == form.username)
    user_db = sesion.scalars(consulta).first()

    #validar credenciales
    if not user_db or not verificar_password(form.password, user_db.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Bearer"},
        )

    #TODO crear token JWT y devolverlo al usuario
    token = crear_token_jwt(user_db.username)
    
    return   {"access_token": token, "token_type": "bearer"}