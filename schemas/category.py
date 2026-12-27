from pydantic import BaseModel 

class CreateCategory(BaseModel):
    name: str 

class ResponseCategory(Basemodel):
    id: int
    name : str

class Config: 
    from_attributes = True