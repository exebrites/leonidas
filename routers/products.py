from datetime import datetime
from decimal import Decimal
from typing import Annotated
from fastapi import APIRouter, Depends , HTTPException, status 
from pydantic import BaseModel, Field, field_validator #, ConfigDict, 
from sqlalchemy.orm import Session , Mapped , mapped_column
from database import Base, get_db
from models import Product
from schemas import ProductInput
from sqlalchemy import select


router = APIRouter(prefix="/products", tags=["products"])


# crear producto
@router.post("/", status_code=201) 
# TODO : definir respuesta del modelo producto 
# TODO : utilizar macreo para status code

def create_product(
    sesion: Annotated[Session, Depends(get_db)],
    product: ProductInput
):
    """
    Create a new product.
    """
    # Logic to create a new product

    #validar nombre_producto unico en db
    consulta = select(Product).where(Product.nombre_producto == product.nombre_producto)
    product_db = sesion.scalars(consulta).first()
    if product_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El nombre del producto ya existe")

    #crear nuevo producto
    nuevo_producto = Product(
        nombre_producto=product.nombre_producto,
        descripcion=product.descripcion,
        precio=product.precio,
        cantidad_stock=product.cantidad_stock,
        imagen=product.imagen, #TODO subir una imagen y guardar la url en la db
        fecha_creacion=datetime.now().isoformat(),
        fecha_actualizacion=datetime.now().isoformat()
    )
    sesion.add(nuevo_producto)
    sesion.commit()
    sesion.refresh(nuevo_producto)

    return {"id": nuevo_producto.id, "nombre_producto": nuevo_producto.nombre_producto}


# listar productos 

# obtener producto por id