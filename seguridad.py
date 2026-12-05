from pwdlib import PasswordHash

password_hash  = PasswordHash.recommended()
def hashear_password(password: str) -> str:
    """Hash a password using bcrypt."""

    return password_hash.hash(password)

def verificar_password(password: str, hashed_password: str) -> bool:
    """Verify a password against a hashed password."""
    return password_hash.verify(password, hashed_password)