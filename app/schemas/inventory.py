
from typing import Optional, List
from pydantic import BaseModel, ConfigDict


class CategoryResponse(BaseModel):
    id: int
    name: str
    slug: str

    model_config = ConfigDict(from_attributes=True)


class ProductResponse(BaseModel):
    id: int
    name: str
    size: Optional[str] = None
    price: float
    category: Optional[str] = None
    quantity: int

    model_config = ConfigDict(from_attributes=True)


class CategoryProductsResponse(BaseModel):
    category: str
    total_products: int
    products: List[ProductResponse]