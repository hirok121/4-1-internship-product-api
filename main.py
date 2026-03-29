from fastapi import FastAPI
from routers import products

app = FastAPI(title="Product API")

app.include_router(products.router)
