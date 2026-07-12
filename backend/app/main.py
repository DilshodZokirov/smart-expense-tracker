from fastapi import FastAPI

from app.routers.expense import router as expense_router
from app.routers.category import router as category_router
from app.routers.auth import router as auth_router
from app.routers.dashboard import router as dashboard_router
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from app.exceptions.base import AppException
from app.routers.income_category import router as income_category_router
from app.routers.income import router as income_router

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


@app.exception_handler(AppException)
async def app_exception_handler(
        request: Request,
        exc: AppException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.message
        }
    )


app.include_router(expense_router)
app.include_router(auth_router)
app.include_router(category_router)
app.include_router(dashboard_router)
app.include_router(income_category_router)
app.include_router(income_router)
