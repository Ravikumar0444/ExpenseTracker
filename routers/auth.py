from fastapi import APIRouter , Depends , status , HTTPException
from database.database import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from database.models import Users
from schemas.user import CreateUser , UserResponse
from services.auth_services import hashed_password

router = APIRouter(
    prefix = '/auth',
    tags = ['Auth']
)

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

