from passlib.context import CryptContext

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hashed_password(password:str):
    return bcrypt_context.hash(password)