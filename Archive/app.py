
from fastapi import FastAPI

app = FastAPI(
    title="E-commerce API",
    description="A simple e-commerce application for DevOps learning",
    version="1.0.0"
)

products = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Mobile", "price": 25000},
    {"id": 3, "name": "Headphones", "price": 2000}
]


@app.get("/")
def home():
    return {
        "message": "Welcome to E-commerce API"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/products")
def get_products():
    return {
        "products": products
    }
