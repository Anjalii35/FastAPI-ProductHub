from pydantic import BaseModel

# Inheriting BaseModel gives this class Pydantic's validation functionality.
class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
