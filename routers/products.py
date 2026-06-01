from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from data.mock_data import products, next_product_id

router = APIRouter(prefix="/products", tags=["Products"])

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    category: Optional[str] = None

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    category: Optional[str] = None

@router.get("/", summary="List all products")
def list_products(category: Optional[str] = Query(None, description="Filter by category")):
    result = products
    if category:
        result = [p for p in products if p.get("category", "").lower() == category.lower()]
    return {"data": result, "total": len(result)}

@router.get("/{product_id}", summary="Get a product by ID")
def get_product(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    return product

@router.post("/", status_code=201, summary="Create a new product")
def create_product(body: ProductCreate):
    new_product = {"id": next_product_id(), **body.dict()}
    products.append(new_product)
    return new_product

@router.put("/{product_id}", summary="Update a product")
def update_product(product_id: int, body: ProductUpdate):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    for k, v in body.dict(exclude_unset=True).items():
        product[k] = v
    return product

@router.delete("/{product_id}", summary="Delete a product")
def delete_product(product_id: int):
    product = next((p for p in products if p["id"] == product_id), None)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product {product_id} not found")
    products[:] = [p for p in products if p["id"] != product_id]
    return {"message": f"Product {product_id} deleted"}
