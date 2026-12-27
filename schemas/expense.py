from pydantic import BaseModel
from datetime import date
from decimal import Decimal

class CreateExpense(BaseModel):
    title: str
    amount: Decimal
    description: str
    expense_date: date 
    category_id: int

class ExpenseResponse(BaseModel):
    id: int
    title:str
    amount: Decimal
    description: str
    expense_date: date
    category_id: int

class Config: 
    from_attributes = True