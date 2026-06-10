import jwt 

SECRET_KEY="03559b324d7d32dbbc427f3705c9465e8cc4226f9edebf1a2b0d8a914158b91e"
ALGORITHM="HS256"

token = jwt.encode(
    {"sub": "samuel"},
    SECRET_KEY,
    algorithm="HS256"
)

payload = jwt.decode(
    token, 
    SECRET_KEY,
    algorithms=["HS256"]
)

