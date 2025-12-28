from uuid import UUID
from fastapi import APIRouter, HTTPException, Depends, Body
from sqlalchemy.orm import Session
from db.database import get_db
from controller import product
from schemas.product_schema import ProductCreate, ProductResponse
from setting.utils import get_offset_limit, get_pages_records, get_current_user
router = APIRouter(prefix="/products", tags=["Products"])
from crud.crud import DatabaseApi as crud

@router.post("/", response_model=ProductCreate)
def create_product(data: ProductCreate, db: Session = Depends(get_db)):
    return product.create_new_product(data, db)

@router.get("")
def list_product(data=Depends(product.get_list_products)):
    return data

@router.delete("/products")
def delete_product(product_id: str, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return crud.delete_product(db, product_id, current_user)

@router.put("/edit-product")
def edit_product(id:UUID,name: str= Body(None), description: str = Body(None), price: float = Body(None), category_name: str = Body(None), db: Session = Depends(get_db),current_user = Depends(get_current_user)
):
    return crud.edit_product(db, id, name, description, price, category_name)