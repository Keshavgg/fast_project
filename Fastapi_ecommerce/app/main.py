from typing import Optional

from fastapi import FastAPI,HTTPException

from service.product import a1
app=FastAPI()

@app.get('/')
def root():
    return{"message":"wecome to fastapi"}

@app.get("/name")
def d():
    return {"keshav"}

@app.get("/name/{id}")
def f(id:int):
    l=[1,2,3,4,5,6]
    return (l[id] if l[id] 
            else  HTTPException(status_code=400,detail="naah"))

@app.get("/pro")
def c():
    return a1()
@app.get("/products")
def list_products(name: Optional[str] = None):
    # 1. Sabse pehle apne JSON se saare products utha lo
    products = a1()

    # 2. Agar user ne 'name' likh kar kuch search kiya hai, toh filter lagao
    if name:
        needle = name.strip().lower()
        products = [p for p in products if needle in p.get("name", "").lower()]

    # 3. Agar search karne ke baad koi product nahi mila, toh 404 Error fek do
    if not products:
        raise HTTPException(
            status_code=404, 
            detail=f"No product found matching name={name}"
        )

    # 4. Total count nikalo aur actual products ke saath return kar do
    total = len(products)
    
    return {
        "total": total,
        "products": products  # Screenshot mein yeh line missing thi!
    }