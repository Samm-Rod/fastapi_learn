# app/utils/security/test_jwt.py 

from app.utils.security.jwt_handler import (
    create_acces_token, 
    verify_token
)

token = create_acces_token(
    {
        "sub": "samuel@gmail.com"
    }
)

print(token)

payload = verify_token(token)

print(payload)