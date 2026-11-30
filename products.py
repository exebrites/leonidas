from datetime import datetime
from decimal import Decimal
from typing import Annotated
from fastapi import APIRouter, Depends #, , HTTPException, Response 
from pydantic import BaseModel, Field, field_validator #, ConfigDict, 
# from sqlalchemy import (
#     CheckConstraint,
#     DateTime,
#     Integer,
#     Numeric,
#     String,
#     Text,
#     func,
#     select,
# )
from sqlalchemy.orm import Session , Mapped , mapped_column

from database import Base, get_db

class Product(Base):
    __tablename__ = "products"
    # __table_args__ = (
    #     CheckConstraint("price >= 0", name="ck_products_price_non_negative"),
    #     CheckConstraint("stock >= 0", name="ck_products_stock_non_negative"),
    # )

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    stock: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )


class ProductInput(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    description: str | None = Field(default=None, max_length=2000)
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    stock: int = Field(default=0, ge=0)

    @field_validator("name")
    @classmethod
    def strip_name(cls, value: str) -> str:
        normalized = value.strip()
        if not normalized:
            raise ValueError("name must not be blank")
        return normalized


class ProductRead(BaseModel):
    # model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    price: Decimal
    stock: int
    created_at: datetime
    updated_at: datetime


router = APIRouter(prefix="/products", tags=["products"])


# def _get_product_or_404(db: Session, product_id: int) -> Product:
#     product = db.get(Product, product_id)
#     if product is None:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
#     return product


# @router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
@router.post("", response_model=ProductRead, status_code=201)
def create_product(payload: ProductInput, db: Annotated [Session, Depends(get_db)]):
    product = Product(**payload.model_dump())
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


# @router.get("", response_model=list[ProductRead])
# def list_products(db: Session = Depends(get_db)) -> list[Product]:
#     return list(db.scalars(select(Product).order_by(Product.id)).all())


# @router.get("/{product_id}", response_model=ProductRead)
# def read_product(product_id: int, db: Session = Depends(get_db)) -> Product:
#     return _get_product_or_404(db, product_id)


# @router.put("/{product_id}", response_model=ProductRead)
# def replace_product(
#     product_id: int, payload: ProductInput, db: Session = Depends(get_db)
# ) -> Product:
#     product = _get_product_or_404(db, product_id)
#     for field, value in payload.model_dump().items():
#         setattr(product, field, value)
#     db.commit()
#     db.refresh(product)
#     return product


# @router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_product(product_id: int, db: Session = Depends(get_db)) -> Response:
#     product = _get_product_or_404(db, product_id)
#     db.delete(product)
#     db.commit()
#     return Response(status_code=status.HTTP_204_NO_CONTENT)
