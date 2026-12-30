from fastapi import APIRouter , Depends , status , HTTPException
from database.database import get_db
from routers.auth import get_current_user
from sqlalchemy.orm import Session
from typing import Annotated
from schemas.expense import ExpenseResponse , CreateExpense
from database.models import Expenses

router = APIRouter(
    prefix='/expenses',
    tags=['Expenses']
)

db_dependency = Annotated[Session , Depends(get_db)] 
user_dependency = Annotated[dict , Depends(get_current_user)]

@router.post("/" , status_code=status.HTTP_201_CREATED , response_model=ExpenseResponse)
def create_expense(db : db_dependency , 
                       user : user_dependency,
                       create_expense : CreateExpense
                       ):
    if user is None:
        raise HTTPException(status_code = 401 , 
                            detail='Authentication Failed')
    new_expense = Expenses(**create_expense.model_dump() , user_id = user.id)    # model_dump() converts your Pydantic schema into a Python dictionary.
                                                                                        # ** unpacks that dictionary into keyword arguments.
    db.add(new_expense)
    db.commit()

    db.refresh(new_expense)

    return new_expense

@router.get("/" , status_code=status.HTTP_200_OK)
async def get_all_expense(db : db_dependency , 
                          user : user_dependency):
    if user is None:
        raise HTTPException(status_code=401 ,
                            detail='Authentication failed')
    return db.query(Expenses).filter(Expenses.user_id == user.id).all()

@router.get("/{expense_id}" , status_code=status.HTTP_200_OK)
async def get_specific_expense(db : db_dependency,
                               user : user_dependency ,
                               expense_id : int):
    if user is None:
        raise HTTPException(status_code=401 ,
                            detail='Authentication failed')
    expense = db.query(Expenses).filter(Expenses.user_id == user.id , Expenses.id == expense_id).first()

    if expense is None:
        raise HTTPException(status_code = 404 , 
                            detail='Expense not found')
    return expense


@router.put("/{expense_id}" , response_model=ExpenseResponse)
async def update_expense(db : db_dependency , 
                         user : user_dependency ,
                         expense_id : int,
                         expense_request : CreateExpense
                         ):
    if user is None:
        raise HTTPException(status_code=401 , 
                            detail='Authentication failed')
    expense = db.query(Expenses).filter(Expenses.user_id == user.id , Expenses.id == expense_id).first()

    if expense is None:
        raise HTTPException(status_code=404 ,
                            detail='Expense not found')
    expense.title = expense_request.title
    expense.amount = expense_request.amount
    expense.description = expense_request.description
    expense.expense_date = expense_request.expense_date
    expense.category_id = expense_request.category_id

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense
    
@router.delete("/{expense_id}")
async def delete_expense(db : db_dependency ,
                         user : user_dependency,
                         expense_id : int):
    if user is None:
        raise HTTPException(status_code=401 ,
                            detail='Authentication failed')
    expense = db.query(Expenses).filter(Expenses.id == expense_id , Expenses.user_id == user.id).first()

    if expense is None:
        raise HTTPException(status_code=404 , 
                            detail='Expense not found')
    db.delete(expense)
    db.commit()

    return {"message": "Expense deleted successfully"}


    
                       