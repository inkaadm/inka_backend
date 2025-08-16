from sqlalchemy.orm import Session
import models
from models import ProductDB, ProductCreate, Product

def get_product(db: Session, product_id: int):
    return db.query(ProductDB).filter(ProductDB.id == product_id).first()

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(ProductDB).offset(skip).limit(limit).all()

def create_product(db: Session, product: ProductCreate):
    db_product = ProductDB(
        name=product.name,
        category=product.category,
        price=product.price,
        stock=product.stock,
        description=product.description,
        features=product.features,
        images=product.images
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def update_product(db: Session, product_id: int, product: ProductCreate):
    db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if db_product:
        db_product.name = product.name
        db_product.category = product.category
        db_product.price = product.price
        db_product.stock = product.stock
        db_product.description = product.description
        db_product.features = product.features
        db_product.images = product.images
        db.commit()
        db.refresh(db_product)
    return db_product

def delete_product(db: Session, product_id: int):
    db_product = db.query(ProductDB).filter(ProductDB.id == product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return True
    return False

def get_products_by_category(db: Session, category: str):
    return db.query(ProductDB).filter(ProductDB.category == category).all()
