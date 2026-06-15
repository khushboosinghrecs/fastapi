from fastapi import FastAPI , Request
from mockData import products
from dtos import ProductDTO

app = FastAPI();


# // http://127.0.0:8000/home

@app.get("/")
def root():
    return "Welcome to Fastapi"


@app.get("/home")
def home():
    return "Welcome to Fastapi home"

@app.get("/contact")
def contact():
    return 'You can contact us at any time'

#  // http://127.0.0:8000/products/1   path params (fixed dynamic value)
#  // http://127.0.0:8000/products?id=1&title=product1&price=10.99&count=100   query params 
@app.get("/products")
def get_products():
    return products


# patha params
@app.get('/products/{product_id}')
def get_product_by_id(product_id : int, date : str):
    # Find the product with the given ID else return error;

    product = None
    for oneProduct in products:
        if oneProduct.get('id') == product_id:
            product = oneProduct
            return oneProduct

    return {
        "error": "Product not found"
    }

@app.get('/greet')
def greet(name : str, age : int):
    return {"message": f"Hello {name}, you are {age} years old"}


@app.get('/api')
def api_req(request : Request):
    print(request.query_params)
    query_params = dict(request.query_params)
    return {"message": f"Hello {query_params.get('name')}, you are {query_params.get('age')} years old"}


# different types of http methods
#  body, headers, request headers, cookies, files, form data, query params, path params
# pydentic

@app.post('/create-product')
def create_product(product_data :ProductDTO, request : Request):
    request_data = dict(product_data)
    req_data = product_data.model_dump()
    print(product_data, request_data)
    products.append(request_data)
    return {"message": "Product created successfully", "product": request_data, "product_data": products}


@app.put('/update-product/{product_id}')
def update_product(product_data : ProductDTO, product_id : int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get('id') == product_id:
            products[index] = product_data
            return {"message": "Product updated successfully", "product": products[index],"products": products}

    return {
        "error": "Product not found"
    }


@app.delete('/delete-product/{product_id}')
def delete_product(product_id : int):
    for index, oneProduct in enumerate(products):
        if oneProduct.get('id') == product_id:
            deleted_product = products.pop(index)
            return {"message": "Product deleted successfully", "product": deleted_product, "products": products}

    return {
        "error": "Product not found"
    }
#  how to validate data using pydantic models
# How to call different http methods using postman

