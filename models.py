from sqlalchemy import Column, Integer, String, Float
from pydantic import BaseModel

from database import Base


class ProductModel(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)


class ProductUpdate(BaseModel):
    name: str
    price: float