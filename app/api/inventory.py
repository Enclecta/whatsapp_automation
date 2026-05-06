
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.inventory import (
    CategoryResponse,
    ProductResponse,
    CategoryProductsResponse,
)
from app.services.inventory_service import (
    get_all_categories,
    get_products_by_category_name,
)

router = APIRouter(prefix="/inventory", tags=["Inventory"])


@router.get("/categories", response_model=list[CategoryResponse])
def read_categories(db: Session = Depends(get_db)):
    return get_all_categories(db)


@router.get("/categories/{category_name}/products", response_model=CategoryProductsResponse)
def read_products_by_category(category_name: str, db: Session = Depends(get_db)):
    products = get_products_by_category_name(db, category_name)

    if not products:
        raise HTTPException(status_code=404, detail="No products found for this category")

    return {
        "category": category_name,
        "total_products": len(products),
        "products": products,
    }