from app.services.expense_service import ExpenseService
from app.services.category_service import CategoryService
# from app.services.user_service import UserService


def get_expense_service() -> ExpenseService:
    return ExpenseService()


def get_category_service() -> CategoryService:
    return CategoryService()

#
# def get_user_service() -> UserService:
#     return UserService()
