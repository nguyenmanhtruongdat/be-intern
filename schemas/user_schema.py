from pydantic import BaseModel
from typing import Optional, Dict, Any
from .general import ListGeneral,ID_NAME

class UserInformation(BaseModel):
    phone: str = ""
    address: str = ""
class UserCreate(BaseModel):
    username: str
    password: str
    information: UserInformation = UserInformation()

class UserResponse(BaseModel):
    id: str
    username: str
    information: Optional[UserInformation] = None

class LoginRequest(BaseModel):
    username: str
    password: str

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    # token_type: str = "bearer"
