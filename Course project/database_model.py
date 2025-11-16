from pydantic import BaseModel
from sqlalchemy.ext.declarative  import declarative_base
from sqlalchemy import Column, Integer, String, Float

Base = declarative_base()



class Product(Base):
    __tablename__ = "products"
     
    id = Column(Integer,primary_key = True, index = True)
    product_name = Column(String,index = True)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)


 

 
