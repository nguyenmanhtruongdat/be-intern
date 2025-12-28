# crud/user_crud.py
from sqlalchemy.orm import Session
from db import models
from schemas import user_schema, product_schema
from fastapi import UploadFile
import shutil
import os
from fastapi import HTTPException,Depends
from datetime import datetime, timedelta
from sqlalchemy.orm.attributes import flag_modified
import uuid
class DatabaseApi:
    def __init__(self, current_user):
        db, token_data, _ = current_user
        self.db: Session = db
        self.user = token_data  


    def create_user(db: Session, user: user_schema.UserCreate):
        infor_data = user.information.dict() if user.information else {"phone": "", "address": ""}  
        if user.information:
            infor_data = user.information.dict()
        else:
            infor_data = {"phone": "", "address": ""}
        new_user = models.User(
            id=uuid.uuid4(),
            username=user.username,
            information=infor_data
        )
        new_user.set_password(user.password)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        return new_user


    def edit_information(db: Session, username: str, password: str = None, new_phone: str = None, new_address: str = None):
        # 1. Tìm user theo username
        db_user = db.query(models.User).filter(models.User.username == username).first()
        if not db_user:
            return None 
        if password is not None:
            db_user.password = password
        if db_user.information is None:
            db_user.information = {"phone": "", "address": ""}    
        if new_phone is not None:
            db_user.information["phone"] = new_phone
        if new_address is not None:
            db_user.information["address"] = new_address
        flag_modified(db_user, "information")
        
        db.commit() 
        db.refresh(db_user)
        
        return db_user
    
    def delete_user(db: Session, username: str):
        db_user = db.query(models.User).filter(models.User.username == username).first()
    
        if not db_user:
            return None
        db.delete(db_user)
        db.commit()
        return True
    def delete_product(db: Session, product_id: str):
            db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
        
            if not db_product:
                return None
            db.delete(db_product)
            db.commit()
            return True
    def get_list_products(self, offset: int = None, limit: int = None, text_search: str = None):
        data = self.db.query(models.Product, models.Category).join(
        models.Category, models.Product.category_id == models.Category.id
    )
        if text_search is not None:
            data = data.filter(models.Product.name.ilike(f"%{text_search.lower()}%"))
        
        total = data.count()
        if offset is not None and limit is not None:
            data = data.offset(offset).limit(limit)
            
        records = data.all()
        rc = [
        {
            "id": str(p.id),
            "name": p.name,
            "description": p.description,
            "price": p.price,
            "category_id": p.category_id,
            "category_name": c.name 
        } 
        for p, c in records 
    ]
        return rc, total

    def edit_product(
        db: Session, 
        product_id: str, 
        name: str = None, 
        description: str = None, 
        price: float = None, 
        category_name: str = None
    ):
        db_product = db.query(models.Product).filter(models.Product.id == product_id).first()
        if not db_product:
            return None 
        if name is not None:
            db_product.name = name
        if description is not None:
            db_product.description = description
        if price is not None:
            db_product.price = price
        if category_name is not None and db_product.category:
            db_product.category.name = category_name
                
        db.commit() 
        db.refresh(db_product)
        
        return db_product
    
    @staticmethod
    def create_product(
        db: Session, 
        name: str, 
        price: float, 
        description: str = None, 
        category_name: str = None
    ):
        cat_id = None
        if category_name:
            db_category = db.query(models.Category).filter(models.Category.name == category_name).first()
            if not db_category:
                db_category = models.Category(id=uuid.uuid4(), name=category_name)
                db.add(db_category)
                db.flush() 
            cat_id = db_category.id
        new_product = models.Product(
            id=uuid.uuid4(),
            name=name,
            description=description,
            price=price,
            category_id=cat_id
        )
        
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product
        
    
    def get_list_user(  self,
                    offset: int = None,
                    limit: int = None,
                    text_search:str=None,
    ):
        data=self.db.query(models.User)
        if text_search is not None:
            data = data.filter(models.User.username.ilike(f"%{text_search.lower()}%"))
        total = data.count()
        if offset != None and limit != None:
                data = data.offset(offset).limit(limit)
        data=data.all()
        rc = [
                {  
                    "id": str(record.id),
                    "username": record.username,
                    "information ":record.information
                    
                }
                for record in data
            ]
        return rc, total
    

    


    








