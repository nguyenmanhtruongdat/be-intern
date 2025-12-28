from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from schemas.category_schema import CategoryBase, CategoryCreate
class ProductBase(BaseModel):
    pass

class ProductCreate(ProductBase):
    name: str
    description: Optional[str] = None
    price: float
    category: CategoryCreate 

class ProductResponse(ProductBase):
    pass
