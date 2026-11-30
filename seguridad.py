from pwdlib import PasswordHash

password_hash  = PasswordHash.recommended()
def hashear_password(password: str) -> str:
    """Hash a password using bcrypt."""

    return password_hash.hash(password)