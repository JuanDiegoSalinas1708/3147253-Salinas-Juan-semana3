from pydantic import BaseModel, Field, validator
from typing import Optional

class Product(BaseModel):
    id: Optional[int] = None
    name: str = Field(..., min_length=3, max_length=100)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)

    @validator("name")
    def name_capitalize(cls, v):
        return v.title()
