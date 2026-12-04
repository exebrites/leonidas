from database import Base
from sqlalchemy.orm import Mapped, mapped_column

# modelo de usuario para la base de datos
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] 
