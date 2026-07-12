from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.db.database import get_db
from app.schemas.user import UserCreate, UserLogin, UserResponse
from app.schemas.token import Token
from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

auth_service = AuthService()


@router.post(
    "/token",
    response_model=Token
)
def login_for_access_token(
        form_data: OAuth2PasswordRequestForm = Depends(),
        db: Session = Depends(get_db)
):
    user_data = UserLogin(
        email=form_data.username,
        password=form_data.password
    )

    try:
        return auth_service.login(
            db,
            user_data
        )

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )


@router.post(
    "/register",
    response_model=UserResponse
)
def register(
        user: UserCreate,
        db: Session = Depends(get_db)
):
    try:
        return auth_service.register(
            db,
            user
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post(
    "/login",
    response_model=Token
)
def login(
        user: UserLogin,
        db: Session = Depends(get_db)
):
    try:
        return auth_service.login(
            db,
            user
        )

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )
