from database import Base, engine
#nota : importar los modelos que quieras que se creen las tablas
from user import User
# from products import Product

Base.metadata.create_all(bind=engine)