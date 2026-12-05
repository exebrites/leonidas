from fastapi import FastAPI

from database import Base, engine
from routers.products import router as products_router
from routers.users import router as users_router


app = FastAPI()
app.include_router(products_router)
app.include_router(users_router)






























## fin 