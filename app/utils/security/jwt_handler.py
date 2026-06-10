# app/utils/security/jwt_handler.py

from app.utils.security.auth import ALGORITHM, SECRET_KEY
from datetime import datetime, timedelta
import jwt 


def create_access_token(data: dict):
    payload = data.copy()

    payload["exp"] = (datetime.utcnow()+timedelta(minutes=30))

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def verify_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])