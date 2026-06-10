# app/services/user_service.py 

from sqlalchemy.orm import Session 
from sqlalchemy import select 

from app.models.user import User 
from app.schemas.user_pydantic import UserCreate, UserOut
from app.utils.security.password import hash_password


class UserService:

    @staticmethod
    def create_user(db: Session, data: UserCreate):
        user_exists = db.execute(select(User).where(User.email == data.email)).scalar_one_or_none()

        if user_exists:
            raise ValueError("Usuário já existe")
        
        hashed_password = hash_password(data.password)
        
        user = User(name=data.name, email=data.email, password=hashed_password)

        db.add(user)
        db.commit()
        db.refresh(user)

        return user 
    
    @staticmethod
    def remove_user(db: Session, user_id: int):
        user = db.get(User, user_id)

        if not user:
            raise ValueError("Usuário não encontrado")
        
        db.delete(user)
        db.commit()

        