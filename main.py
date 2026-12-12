# This is a sample Python script.

from fastapi import FastAPI
from models import Product
app=FastAPI()

@app.get("/")
def print_hi():
    return f'Hi, Iam neethu'

@app.get("/products")
def get_all_products():
    return products

@app.post("/product")
def add_product(product:Product):
    products.append(product)
    return product

@app.get("/product/{id}")
def get_all_products(id:int):
    for product in products:
        if product.id==id:
            return product
    else:
        return "product not found"


products=[
    Product(id=1,name="phone",description="budget phone",price=99,quantity=10),
    Product(id=2, name="laptop", description="gaming laptop", price=999, quantity=3),
    Product(id=1, name="washing machine", description="AI washing machine", price=123, quantity=2)

]

if __name__ == '__main__':
    print_hi('PyCharm')

