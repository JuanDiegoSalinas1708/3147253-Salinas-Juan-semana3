from models.product import Product

products_db = []
counter = 1

def get_products():
    return products_db

def get_product(product_id: int):
    return next((p for p in products_db if p.id == product_id), None)

def create_product(product: Product):
    global counter
    product.id = counter
    products_db.append(product)
    counter += 1
    return product

def update_product(product_id: int, product: Product):
    for idx, p in enumerate(products_db):
        if p.id == product_id:
            product.id = product_id
            products_db[idx] = product
            return product
    return None

def delete_product(product_id: int):
    global products_db
    products_db = [p for p in products_db if p.id != product_id]
    return {"message": f"Producto {product_id} eliminado"}
