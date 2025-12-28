from fastapi import HTTPException,Depends
from sqlalchemy.orm import Session
from db.database import get_db
from schemas.product_schema import ProductCreate,ProductResponse
from setting.utils import get_offset_limit,get_pages_records,get_current_user
from crud.crud import DatabaseApi as crud
from db import models
def get_list_products(text_search:str=None, current_user = Depends(get_current_user), offset_limit=Depends(get_offset_limit)):
    db = crud(current_user)
    offset,limit=offset_limit
    data, total = db.get_list_products(offset,limit,text_search)
    if not data:
        raise HTTPException(status_code=404, detail="No products found")
    data=data, total
    return get_pages_records(data,offset_limit)

def create_new_product(product: ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(
        db=db, 
        name=product.name, 
        price=product.price, 
        description=product.description, 
        category_name=product.category.name
    )

def edit_product(product: ProductCreate, db: Session = Depends(get_db), current_user = Depends(get_current_user)):    
    return crud.edit_product(db, product)

def delete_product(product_id: str, db: Session = Depends(get_db), current_user = Depends(get_current_user)):    
    return crud.delete_product(db, product_id, current_user)
def edit_product(db: Session, name: str, description: str, price: float, category_name: str):
   
    updated_product = crud.edit_product(
        db=db, 
        name=name, 
        description=description, 
        price=price, 
        category_name=category_name
    )
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    return {"message": "Cập nhật thành công"}