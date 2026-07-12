from sqlalchemy.orm import Session

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user import UserCreate, UserLogin
from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)


class AuthService:

    def __init__(self):
        self.repository = UserRepository()

    def register(
            self,
            db: Session,
            data: UserCreate
    ) -> User:

        existing_email = self.repository.get_by_email(
            db,
            data.email
        )

        if existing_email:
            raise ValueError(
                "Email already registered"
            )

        existing_username = self.repository.get_by_username(
            db,
            data.username
        )

        if existing_username:
            raise ValueError(
                "Username already taken"
            )

        user = User(
            username=data.username,
            email=data.email,
            password_hash=hash_password(
                data.password
            )
        )

        return self.repository.create(
            db,
            user
        )

    def login(
            self,
            db: Session,
            data: UserLogin
    ) -> dict:

        user = self.repository.get_by_email(
            db,
            data.email
        )

        if not user:
            raise ValueError(
                "Invalid credentials"
            )

        if not verify_password(
                data.password,
                user.password_hash
        ):
            raise ValueError(
                "Invalid credentials"
            )

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }
