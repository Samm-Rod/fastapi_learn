from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session 
from sqlalchemy import select 

from app.db.database import get_db
from app.models.user import User
from app.schemas.user_pydantic import UserCreate, UserOut
from app.services.user_service import UserService
from app.utils.security.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/", response_model=list[UserOut])
async def list_users(_: User = Depends(get_current_user), db: Session = Depends(get_db)):
    result = db.execute(select(User))
    return result.scalars().all() 


@router.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: int, _: User = Depends(get_current_user) ,db: Session = Depends(get_db)):
    user = db.get(User, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return user 


@router.post("/", response_model=UserOut, status_code=201)
async def create_user(data: UserCreate, db: Session = Depends(get_db)):
    try:
        return UserService.create_user(db, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    try:
        UserService.remove_user(db, user_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

