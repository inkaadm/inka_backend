from sqlalchemy import Column, Integer, String, Float, ARRAY
from sqlalchemy.ext.declarative import declarative_base
from pydantic import BaseModel
from typing import List

Base = declarative_base()

# Modelo SQLAlchemy para la base de datos
class ProductDB(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    stock = Column(Integer, nullable=False)
    description = Column(String, nullable=True)
    features = Column(ARRAY(String), nullable=True)
    images = Column(ARRAY(String), nullable=True)

# Modelo Pydantic para la API
class ProductBase(BaseModel):
    name: str
    category: str
    price: float
    stock: int
    description: str = ""
    features: List[str] = []
    images: List[str] = []

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        from_attributes = True
