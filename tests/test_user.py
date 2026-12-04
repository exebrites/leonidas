#test para verificar que el cliente de prueba se crea correctamente

# def test_rutas(client):
#     paths = client.app.openapi()["paths"]
#     for path, methods in paths.items():
#         print(path, list(methods.keys()))
def test_sesion(session):
    assert session is not None

def test_crear_usuario(client):
    # Datos de prueba para crear un usuario
    payload = {
        "username": "testuser",
        "password": "clave123"
    }
    
    # Enviar la solicitud POST para crear el usuario
    response = client.post("/users/", json=payload)
    # Verificar que la respuesta sea exitosa
    assert response.status_code == 201, response.text
