from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.db.database import get_db
from app.models.user import User
from app.utils.security.jwt_handler import verify_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = verify_token(token)

        email = payload.get("sub")

        if not email:
            raise HTTPException(status_code=401, detail="Token inválido")
        
        user = db.execute(select(User).where(User.email == email)).scalar_one_or_none()

        if not user:
            raise HTTPException(status_code=401, details="Usuário não encontrado")
        return user 
    
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido")
    
    