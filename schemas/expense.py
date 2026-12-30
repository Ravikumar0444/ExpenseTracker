from pydantic import BaseModel
from datetime import date
from decimal import Decimal

class CreateExpense(BaseModel):
    title: str
    amount: Decimal
    description: str
    expense_date: date 
    category_id: int | None = None

class ExpenseResponse(BaseModel):
    id: int
    title:str
    amount: Decimal
    description: str
    expense_date: date
    category_id: int | None = None

class Config: 
    from_attributes = True