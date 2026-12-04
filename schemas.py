from pydantic import BaseModel, Field, field_validator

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
