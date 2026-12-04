# importar e instalar librarias necesarias pytest y httpx
import pytest
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from database import Base, get_db
from sqlalchemy.orm import Session
from  main import app
from fastapi.testclient import TestClient
from models import User

#declorardor fixture
@pytest.fixture
#funcion engine
def engine(): 
#retornar motor
    motor = create_engine(
        'sqlite://',
         connect_args={"check_same_thread": False},
         poolclass=StaticPool
    )
    return motor



#definir sesion
@pytest.fixture
def session(engine):
#crear tablas
    Base.metadata.create_all(bind=engine)
#crear sesion
    with Session(bind=engine) as s:
        yield s
#borrar tablas
    Base.metadata.drop_all(bind=engine)

#definir cliente
@pytest.fixture
def client(session):
#setear la dependencia de la sesion
    def obtener_sesion():
        yield session

    app.dependency_overrides[get_db] = obtener_sesion
    with  TestClient(app) as test_client:
        yield test_client
#borrar la dependencia de la sesion
    app.dependency_overrides.clear()
