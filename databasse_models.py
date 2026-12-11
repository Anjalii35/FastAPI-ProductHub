from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
# declarative_base() ek function hai. Ye ek special Python class create karke return karta hai.

class Product(Base):
# Base ko inherit krne se abh Product SQLAlchemy system ka part ban gaya aur Product ki table info Base ke metadata mein register kar deta hai.

    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)