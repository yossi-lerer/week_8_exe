from fastapi import FastAPI, HTTPException, Request # type: ignore
from pydantic import BaseModel, PositiveFloat, PositiveInt
from mysql_connect import configuration_db, sql_query
configuration_db()
app = FastAPI()

class Book(BaseModel):
    title: str 
    author: str
    price: PositiveFloat
    stock: PositiveInt
    category: str

@app.middleware("http")
async def log_requests(request: Request, call_next):
    response = await call_next(request)
    print(request.method + " " + request.url.path + " -> " + str(response.status_code))
    return response

@app.get("/books")
def get_books(category=None):
    if category == None:
        return {"success": True, "data": sql_query("SELECT * FROM students")}
    else:
        return {"success": True, "data": sql_query("SELECT * FROM students WHERE category = %s LIMIT 100", (category,))}

@app.get("/books/{book_id}")
def get_books_by_id(book_id):
    book = sql_query("SELECT * FROM students WHERE ID = %s", (book_id,))
    if book != []:
        return {"success": True, "data": book}
    raise HTTPException(status_code=404, detail={"success": False, "message": "Book not found"}) 

@app.post("/books")
def add_book(book:Book):
    new_book = sql_query("INSERT INTO students (name, author, price, stock, category) VALUES (%s, %s, %s, %s, %s)", (book.title, book.author, book.price, book.stock, book.category), commit=True, lastrowid=True)
    return { "success": True, "data": sql_query("SELECT * FROM students WHERE ID = %s", (new_book,))}

@app.put("/books/{book_id}")
def update_book(book_id, book:Book):
    if sql_query("SELECT * FROM students WHERE ID = %s", (book_id,)) == []:
        raise HTTPException(status_code=404, detail={"success": False, "message": "Book not found"})
    sql_query("update students set name = %s, author = %s, price = %s, stock = %s, category = %s where  id = %s;", (book.title, book.author, book.price, book.stock, book.category, book_id), commit=True, lastrowid=True)
    return { "success": True, "data": sql_query("SELECT * FROM students WHERE ID = %s", (book_id,))}

@app.delete("/books/{book_id}")
def delete_book(book_id):
    if sql_query("SELECT * FROM students WHERE ID = %s", (book_id,)) == []:
        raise HTTPException(status_code=404, detail={"success": False, "message": "Book not found"})
    sql_query("DELETE FROM `students` WHERE `id`=%s", (book_id, ), commit=True, lastrowid=True)
    return { "success": True, "data": {"deleted_id": book_id}}

@app.get("/books/{book_id}/sale-price")
def get_book_sale(book_id, discount_percent: float):
    if sql_query("SELECT * FROM students WHERE ID = %s", (book_id,)) == []:
        raise HTTPException(status_code=404)
    if discount_percent < 0 or discount_percent > 100:
        raise HTTPException(status_code=400, detail="The discount must be between 0 and 100.")
    book = sql_query("SELECT * FROM students WHERE ID = %s", (book_id,))
    sale_price = round(float(book[0]["price"]) * (100 - discount_percent) / 100, 2)
    return {"success": True, "data": {"book_id": book_id, "original_price": float(book[0]["price"]), "discount_percent": discount_percent, "sale_price": sale_price}}

@app.get("/stats/inventory-value")
def inventory_value():
    total_inventory_value = 0
    books = sql_query("SELECT price, stock FROM students")
    for book in books:
        total_inventory_value += round(float(book["price"]) * float(book["stock"]), 2)
    return {"success": True, "data": {"books_count": len(books), "inventory_value": total_inventory_value}}