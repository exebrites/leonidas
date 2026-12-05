from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta,timezone
password_hash  = PasswordHash.recommended()
def hashear_password(password: str) -> str:
    """Hash a password using bcrypt."""

    return password_hash.hash(password)

def verificar_password(password: str, hashed_password: str) -> bool:
    """Verify a password against a hashed password."""
    return password_hash.verify(password, hashed_password)

def crear_token_jwt(nombre_usuario: str) -> str:
    """Create a JWT token."""
    # TODO: Implement JWT token creation
    payload = {"sub": nombre_usuario, "exp": datetime.now(timezone.utc) + timedelta(minutes=30)}
    token = jwt.encode(payload, "your_secret_key", algorithm="HS256")
    return token