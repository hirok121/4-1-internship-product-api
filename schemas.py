from pydantic import BaseModel, Field
from typing import Optional


class ProductBase(BaseModel):
    name: str = Field(
        ..., min_length=2, max_length=100, description="Name of the product"
    )
    description: Optional[str] = Field(
        None, max_length=500, description="Detailed description of the product"
    )
    price: float = Field(..., gt=0, description="Price must be greater than zero")


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = Field(
        None, min_length=2, max_length=100, description="Updated name of the product"
    )
    description: Optional[str] = Field(
        None, max_length=500, description="Updated description of the product"
    )
    price: Optional[float] = Field(
        None, gt=0, description="Updated price must be greater than zero"
    )


class Product(ProductBase):
    id: int
    is_deleted: bool

    class Config:
        from_attributes = True
