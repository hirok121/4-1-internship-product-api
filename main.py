from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pathlib import Path

from routers import products

app = FastAPI(title="Product API")

app.include_router(products.router)


@app.get("/", response_class=HTMLResponse, tags=["interface"])
def read_root():
    # Return a basic HTML file for the frontend
    html_content = Path("index.html").read_text()
    return HTMLResponse(content=html_content)
