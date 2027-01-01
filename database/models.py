from database.database import Base , get_db
from sqlalchemy import Column , Integer , String , ForeignKey , Float , Date
class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer , primary_key=True , index=True)
    username = Column(String , unique=True , nullable=False)
    email = Column(String  , unique=True , nullable=False)
    hashed_password = Column(String , nullable=False)

class Categories(Base):
    __tablename__ = 'categories'
    id = Column(Integer , primary_key=True , index= True)
    name = Column(String , nullable=False)
    user_id = Column(Integer , ForeignKey('users.id') , nullable = False)

class Expenses(Base):
    __tablename__ = 'expenses'
    id = Column(Integer , primary_key=True , index=True)
    title = Column(String , nullable=False)
    amount = Column(Float , nullable=False)
    description = Column(String)
    expense_date = Column(Date)
    user_id = Column(Integer , ForeignKey('users.id'))
    category_id = Column(Integer , ForeignKey('categories.id') , nullable=True)

class Budgets(Base):
    __tablename__ = 'budgets'
    id = Column(Integer , primary_key=True , index=True)
    amount = Column(Float , nullable=False)
    month = Column(Integer)
    year = Column(Integer)
    user_id = Column(Integer , ForeignKey('users.id'))
    category_id = Column(Integer , ForeignKey('categories.id'))
