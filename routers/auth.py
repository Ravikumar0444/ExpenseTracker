from fastapi import APIRouter , Depends , status , HTTPException
from database.database import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from database.models import Users
from schemas.user import CreateUser , UserResponse
from services.auth_services import hashed_password , authenticate_user , create_access_token , verify_access_token
from fastapi.security import OAuth2PasswordRequestForm , OAuth2PasswordBearer

router = APIRouter(
    prefix = '/auth',
    tags = ['Auth']
)

oauth_bearer = OAuth2PasswordBearer(tokenUrl="/auth/login")

db_dependency = Annotated[Session , Depends(get_db)]

@router.post('/register' , response_model=UserResponse , status_code = status.HTTP_201_CREATED)
async def create_user(db : db_dependency ,
                      create_user_request: CreateUser
                      ):
    # Check whether user is exists or not
    existing_user = db.query(Users).filter(Users.username == create_user_request.username).first()

    if existing_user:
        raise HTTPException(
            status_code=404 ,
            detail = "username already exists"
            )
    # Check whether email is exists or not
    existing_email = db.query(Users).filter(Users.email == create_user_request.email).first()

    if existing_email:
            raise HTTPException(
                status_code=404 ,
                detail = "username already exists"
                )
    
    create_user_model = Users(
         username = create_user_request.username,
         email = create_user_request.email,
         hashed_password = hashed_password(create_user_request.password)
    )

    db.add(create_user_model)
    db.commit()
    db.refresh(create_user_model)

    return create_user_model

@router.post("/login")
async def login_user( form_data : Annotated[OAuth2PasswordRequestForm , Depends()] ,
                     db : db_dependency
                     ):
     find_user = db.query(Users).filter(Users.username == form_data.username).first()
     if not find_user:
          raise HTTPException(status_code= 401 , 
                              detail = 'Invalid username or password')
     
     user = authenticate_user(form_data.username , form_data.password , db)

     if not user:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                              detail='Could not validate users.')
     
     token = create_access_token(user.username , user.id)

     return {'access_token':token , 'token_type':'bearer'}


def get_current_user(token : Annotated[str ,Depends(oauth_bearer)],
                     db : db_dependency
                     ):
     token_data = verify_access_token(token)

     if token_data is None:
          raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                              detail='Invalid or Expire token',
                              headers={'WWW-Authenticate' : 'Bearer'}
                              )
     user = db.query(Users).filter(Users.id == token_data["id"]).first()

     if user is None:
          raise HTTPException(status_code=401,
                              detail='User not found')
     return user
