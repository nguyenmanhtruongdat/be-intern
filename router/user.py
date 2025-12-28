from fastapi import APIRouter, Depends,Query, Body
from sqlalchemy.orm import Session
from db.database import get_db
from controller import user
from schemas.user_schema import LoginResponse,LoginRequest, UserCreate
from typing import List, Optional
from crud.crud import DatabaseApi as crud
from setting.utils import get_current_user
router = APIRouter(prefix="/users", tags=["Users"])
from fastapi import HTTPException

@router.get("")
def get_list_user(data=Depends(user.get_list_user)):
    return data

@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return user.login_user(data, db)

@router.post("/", response_model=UserCreate)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    return user.create_new_user(data, db)

@router.put("/edit-info")
def edit_information(username: str, password: Optional[str] = Body(None), phone: Optional[str] = Body(None), address: Optional[str] = Body(None), 
                     db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    # if current_user[1].username != username:
    #     raise HTTPException(status_code=403, detail="Not authorized to edit this user's information")
    return user.edit_user_information(db,username, password, phone, address)

@router.delete("/delete")
def delete_user(username: str, db: Session = Depends(get_db)):
    return user.delete_user(username, db)
