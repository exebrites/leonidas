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



class ProductInput(BaseModel):

    """
    reglas
    - El identificador del producto debe ser único y autoincremental. (PK)
    - El nombre del producto debe ser único y no puede estar vacío. minimo de 3 caracteres y maximo de 50 caracteres. (*)
    - La descripción del producto es opcional y puede tener un máximo de 200 caracteres.
    - El precio del producto debe ser un número positivo y no puede ser cero. debe tener un máximo de 2 decimales. (*)
    - La cantidad en stock del producto debe ser un número entero no negativo. 
    - La imagen del producto es opcional y debe ser una URL válida.
    - La fecha de creación del producto debe establecerse automáticamente al crear el producto.
    - La fecha de actualización del producto debe establecerse automáticamente al actualizar el producto.
    """

    """
        - nombre_producto
        - descripcion
        - precio
        - cantidad_stock
        - imagen
        - fecha_creacion
        - fecha_actualizacion
    """
    nombre_producto: str = Field(..., min_length=3, max_length=50)
    descripcion: str | None = Field(None, max_length=200)
    precio: float = Field(..., gt=0, le=999999.99)
    cantidad_stock: int = Field(..., ge=0)
    imagen: str | None = Field(None) # analizar regex para validar url
    fecha_creacion: str = Field(...)
    fecha_actualizacion: str = Field(...)

    @field_validator("nombre_producto")
    @classmethod
    def validar_nombre_producto(cls, value: str) -> str:
        nombre_producto = value.strip()
        if nombre_producto is None:
            raise ValueError("El nombre del producto no puede estar vacío")
        return nombre_producto


class ProductRead(BaseModel):
    pass