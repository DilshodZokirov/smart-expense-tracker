from fastapi import FastAPI

from app.models import User, Expense
from app.routers.expense import router as expense_router

print(expense_router.routes)
# Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Expense Tracker API"
)


@app.get("/")
def home():
    return {
        "message": "API is running 🚀"
    }


app.include_router(expense_router)
