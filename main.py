from fastapi import FastAPI
from app.routers.user_router import router as user_routers 
from app.routers import auth_router

app = FastAPI()
app.include_router(user_routers)
app.include_router(auth_router.router)



# uvicorn main:app --reload