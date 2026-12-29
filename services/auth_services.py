from passlib.context import CryptContext
from database.models import Users
import os
from dotenv import load_dotenv
from datetime import datetime , timedelta , timezone
from jose import jwt , JWTError

load_dotenv()

bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 30)
)


def hashed_password(password:str):
    return bcrypt_context.hash(password)

def authenticate_user(username: str , password:str , db):
    user = db.query(Users).filter(username == Users.username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password , user.hashed_password):
        return False

    return user

def create_access_token(username: str , user_id: int):
    payload = {'sub' : username,
               'id' : user_id
               }
    expires = datetime.now(timezone.utc) + timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)
    payload.update({'exp':expires})

    return jwt.encode(payload , SECRET_KEY , algorithm=ALGORITHM)

def verify_access_token(token : str):
    try:
        payload = jwt.decode(token , SECRET_KEY , algorithms=[ALGORITHM])

        username = payload.get("sub")
        user_id = payload.get("id")

        if username is None or user_id is None:
            return None
        
        return {'username' : username , 'id':user_id}

    except JWTError:
        return None
