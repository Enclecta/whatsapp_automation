
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.inventory import Category, Product


def get_all_categories(db: Session):
    return db.query(Category).order_by(Category.name.asc()).all()


def get_products_by_category_name(db: Session, category_name: str):
    return (
        db.query(Product)
        .filter(func.lower(Product.category) == category_name.strip().lower())
        .order_by(Product.name.asc())
        .all()
    )