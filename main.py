# This is a sample Python script.
import database_models
from database import session,engine
from fastapi import Depends,FastAPI
from models import Product
import database_models
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware



app=FastAPI()
app.add_middleware(CORSMiddleware,allow_origins=["http://localhost:3000"],allow_methods=["*"])


database_models.Base.metadata.create_all(bind=engine)



@app.get("/")
def print_hi():
    return f'Hi, Iam neethu'

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def get_all_products(db:Session=Depends(get_db)):
    db_products=db.query(database_models.Product).all()
    return db_products

@app.post("/product")
def add_product(product:Product,db:Session=Depends(get_db)):
    try:
        new_product=db.add(database_models.Product(**product.model_dump()))
        db.commit()
        return new_product
    except Exception as e:
        raise e

@app.get("/product/{id}")
def get_product_by_id(id:int,db:Session=Depends(get_db)):
    db_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if db_product:
        return db_product

    return "product not found"

@app.put("/product/{id}")
def update_product(id:int,product:Product,db:Session=Depends(get_db)):
    updated_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if updated_product:
        updated_product.name=product.name
        updated_product.price=product.price
        updated_product.description=product.description
        updated_product.quantity=product.quantity
        db.commit()
        return "Product updated"
    return "No updated ..."

products=[
    Product(id=1,name="phone",description="budget phone",price=99,quantity=10),
    Product(id=2, name="laptop", description="gaming laptop", price=999, quantity=3),
    Product(id=3, name="washing machine", description="AI washing machine", price=123, quantity=2)

]


def init_db():
    db=session()
    products_count=db.query(database_models.Product.id).count()
    if products_count==0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))
            db.commit()

init_db()

@app.delete("/product/{id}")
def delete_product(id:int,db:Session=Depends(get_db)):
    delete_product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if delete_product:
        db.delete(delete_product)
        db.commit()
        return f"{id} deleted"
    return f"{id} not found"


if __name__ == '__main__':
    print_hi('PyCharm')

