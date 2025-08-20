from fastapi import FastAPI
from routers import products

app = FastAPI(title="API de Productos", version="1.0")

# Incluir los endpoints de productos
app.include_router(products.router)

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de Productos"}