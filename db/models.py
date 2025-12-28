from email.policy import default
from sqlalchemy import Column, Integer, String,DECIMAL,Boolean
from db.database import Base
from passlib.hash import bcrypt
import uuid
from sqlalchemy import JSON
MAX_BCRYPT_LENGTH = 72 
from sqlalchemy import (
    Column, Integer, String, Text, Enum, ForeignKey, Date, DateTime, DECIMAL, func, UniqueConstraint,Index,Computed, UUID
)
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class User(Base):
    __tablename__ = "user"

    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    username = Column(String(255))
    password = Column(String(255))
    information = Column(JSON, nullable=True)
    def verify_password(self, password: str) -> bool:
        truncated_password = password.encode('utf-8')[:MAX_BCRYPT_LENGTH]
        return bcrypt.verify(truncated_password, self.password)

    def set_password(self, password: str):
       truncated_password = password.encode('utf-8')[:MAX_BCRYPT_LENGTH]
       self.password = bcrypt.hash(truncated_password)

class Product(Base):
    __tablename__ = "product"
    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String(255))
    description = Column(Text)
    price = Column(DECIMAL(10, 2))
    category_id = Column(String, ForeignKey("category.id"))
    category = relationship("Category", back_populates="products")
    

class Category(Base):
    __tablename__ = "category"
    # Tự động tạo UUID khi insert
    id = Column(UUID(as_uuid=True), primary_key=True, index=True, default=uuid.uuid4)
    name = Column(String, nullable=False)
    products = relationship("Product", back_populates="category")