from pydantic import BaseModel
from typing import Optional
from uuid import UUID
class CategoryBase(BaseModel):
    pass

class CategoryCreate(CategoryBase):
    name:str

class ProductResponse(CategoryBase):
    pass