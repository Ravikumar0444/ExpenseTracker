from pydantic import BaseModel , EmailStr , Field

class CreateUser(BaseModel):
    username : str = Field(min_length=3)
    email: EmailStr
    password: str = Field(min_length=6)

class UserResponse(BaseModel):
    id:int
    username:str
    email: str

    class Config:               # Pydantic can read data directly from SQLAlchemy objects.
        from_attributes = True     