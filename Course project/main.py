from fastapi import FastAPI ,Depends
from typing import List
from model import Product
import  database_model 
from database import session, engine
from sqlalchemy.orm import Session


app = FastAPI()
database_model.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, product_name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product(id=2, product_name="Laptop", description="A powerful laptop", price= 999.99, quantity=30),
    Product(id=3, product_name="Headphones", description="Noise-cancelling headphones", price=199.99, quantity=20),
    Product(id=4, product_name="Monitor", description="A 27-inch 4K monitor", price=399.99, quantity=15),
    Product(id=5, product_name="Pen", description="A Blue ink pen", price=1.99, quantity=100),
    Product(id=6, product_name="Table", description="A wooden table", price=199.99, quantity=20),
    Product(id=7, product_name="Table tennis", description="A wooden table for me", price=200.00, quantity=10)
]

def get_db():
    db =session()
    try:
        yield db
    finally:
        db.close()

def init_db():
        db = session()
        count = db.query(database_model.Product).count()
        if count == 0:
            for product in products:
                db.add(database_model.Product(**product.model_dump()))
            db.commit()
    

  
init_db()

@app.get("/")
def greet(db: Session = Depends(get_db)):
    db = session()
    db.query()
     
    return products

 
@app.get("/products/{id}")
def get_product_by_id(id: int ):
    for product in products:
        if product.id == id:
            return product
    return "product not found"


@app.post("/products")
def add_product(product: Product,db: Session = Depends(get_db)):  
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return product

@app.put("/products/{id}")
def update_product(id:int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "Product Updated successfully"
    
    return "No Product found"

@app.delete("/products/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if products[i].id == id:
            del products[i]
            return "Product Deleted"
        
    return "Product not found"

