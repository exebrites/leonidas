from database import Base
from sqlalchemy.orm import Mapped, mapped_column

# modelo de usuario para la base de datos
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] 



class Product(Base):
    __tablename__ = "products"

    #identificador del producto
    id: Mapped[int] = mapped_column(primary_key=True) #es autoincremental por defecto
    #nombre del producto 
    nombre_producto: Mapped[str] = mapped_column(unique=True)
    #descripcion del producto
    descripcion: Mapped[str] = mapped_column(nullable=True, max_length=200)
    #precio del producto
    precio: Mapped[float] = mapped_column(nullable=False)
    #cantidad en stock del producto
    cantidad_stock: Mapped[int] = mapped_column(nullable=False)
    #imagen del producto
    imagen: Mapped[str] = mapped_column(nullable=True)
    #fecha de creacion del producto
    fecha_creacion: Mapped[str] = mapped_column(nullable=False)
    #fecha de actualizacion del producto
    fecha_actualizacion: Mapped[str] = mapped_column(nullable=False)
 
