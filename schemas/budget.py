from pydantic import BaseModel
from decimal import Decimal

class CreateBudegt(BaseModel):
    amount = Decimal
    month = int
    year = int
    category_id: int
    category_id: int | None = None

class ResponseBudget(BaseModel):
    id:int
    amount = Decimal
    month = int
    year = int
    category_id: int
    category_id: int | None

class Config:
    from_attributes = True