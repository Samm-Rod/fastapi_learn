from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models.user import User
from app.utils.security.password import verify_password
from app.utils.security.jwt_handler import create_access_token


class AuthService:

    @staticmethod
    def login(db: Session, email: str, password: str):
        user = db.execute(select(User).where(User.email == email)).scalar_one_or_none()

        if not user:
            raise ValueError("Email ou senha inválidos")
        
        if not verify_password(password, user.password): 
            raise ValueError("Email ou senha inválidos")
        
        token = create_access_token(
            {
                "sub": user.email 
            }
        )
        return {"access_token": token, "token_type": "bearer"}