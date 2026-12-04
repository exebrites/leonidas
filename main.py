# from collections.abc import AsyncIterator
# from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import Base, engine
# from products import router as products_router
from routers.users import router as users_router

# @asynccontextmanager
# async def lifespan(_: FastAPI) -> AsyncIterator[None]:
#     Base.metadata.create_all(bind=engine)
#     yield


# app = FastAPI(lifespan=lifespan)
app = FastAPI()
# app.include_router(products_router)
app.include_router(users_router)

@app.get("/")
async def read_root():
    return {"Hello": "World"}































## fin 