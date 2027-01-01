from fastapi import APIRouter , Depends , HTTPException
from database.models import Categories , Users , Expenses
from routers.auth import get_current_user
from database.database import get_db
from sqlalchemy.orm import Session
from typing import Annotated
from schemas.category import CategoryResponse , CreateCategory


router = APIRouter(
    prefix = '/categories',
    tags = ['Categories']
)

db_dependency = Annotated[Session , Depends(get_db)]
user_dependency = Annotated[dict , Depends(get_current_user)]

@router.post('/' , response_model=CategoryResponse)
async def create_category(db : db_dependency , 
                          user : user_dependency , 
                          category : CreateCategory):
    if user is None:
        raise HTTPException(status_code=401 ,
                            detail="Authentication failed")
    new_category = Categories(**category.model_dump() , user_id = user.id)

    db.add(new_category)
    db.commit()

    db.refresh(new_category)

    return new_category

@router.get('/' , response_model= list[CategoryResponse])
async def get_category(db : db_dependency,
                       user : user_dependency):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')

    return db.query(Categories).filter(Categories.user_id == user.id).all()

@router.put('/{category_id}' , response_model=CategoryResponse)
async def update_category(db : db_dependency ,
                          user : user_dependency ,
                          category_id : int , 
                          category : CreateCategory):
    if user is None:
        raise HTTPException(status_code=401 , detail='Authentication failed')

    user_category= db.query(Categories).filter(Categories.id == category_id , Categories.user_id == user.id).first()

    if not user_category:
        raise HTTPException(status_code=404 , detail='Category not found')

    user_category.name = category.name

    db.commit()
    db.refresh(user_category)

    return user_category

