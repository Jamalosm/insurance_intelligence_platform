from models.user import User

from models.role import Role

from core.security import hash_password

from repositories.user_repository import UserRepository
from core.security import (
    verify_password,
    create_access_token
)


class AuthService:

    @staticmethod
    def register(
            db,
            request
    ):

        existing_user = (
            UserRepository.get_by_email(
                db,
                request.email
            )
        )

        if existing_user:

            raise Exception(
                "Email already exists"
            )

        customer_role = (
            db.query(Role)
            .filter(
                Role.name == "CUSTOMER"
            )
            .first()
        )

        user = User(
            username=request.username,
            email=request.email,
            password_hash=hash_password(
                request.password
            ),
            role_id=customer_role.id
        )

        return UserRepository.create_user(
            db,
            user
        )
    
    @staticmethod
    def login(
            db,
            request
    ):

        user = (
            UserRepository.get_by_email(
                db,
                request.email
            )
        )

        if not user:

            raise Exception(
                "Invalid credentials"
            )

        valid = verify_password(
            request.password,
            user.password_hash
        )

        if not valid:

            raise Exception(
                "Invalid credentials"
            )

        token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email
            }
        )

        return token