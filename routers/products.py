from fastapi import APIRouter, HTTPException
from typing import List
from models.product import Product
from services import product_service

router = APIRouter(prefix="/products", tags=["Products"])

@router.get("/", response_model=List[Product])
def list_products():
    return product_service.get_products()

@router.get("/{product_id}", response_model=Product)
def get_product(product_id: int):
    product = product_service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return product

@router.post("/", response_model=Product)
def create_product(product: Product):
    return product_service.create_product(product)

@router.put("/{product_id}", response_model=Product)
def update_product(product_id: int, product: Product):
    updated = product_service.update_product(product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return updated

@router.delete("/{product_id}")
def delete_product(product_id: int):
    return product_service.delete_product(product_id)
