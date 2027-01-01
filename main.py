from fastapi import FastAPI
from database.database import Base , engine
from database.models import Users , Budgets , Categories , Budgets
from routers import auth , expenses , categories

app = FastAPI()

Base.metadata.create_all(bind = engine)

@app.get("/")
async def hello():
    return {"message": "Expense Tracker API"}


app.include_router(auth.router)
app.include_router(expenses.router)
app.include_router(categories.router)

