from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

# Exercise 1 data
data = {
    "Chicken": 76,
    "Computer Science (Major)": 11,
    "Computer Science (Special)": 37,
    "Fish": 6,
    "Information Technology (Major)": 26,
    "Information Technology (Special)": 18,
    "Vegetable": 10
}

# Exercise 1: Stats route
@app.get("/stats")
def stats():
    return JSONResponse(content=data)

# Exercise 2: Calculator routes
@app.get("/add/{a}/{b}")
def add(a: int, b: int):
    return {"result": a + b}

@app.get("/subtract/{a}/{b}")
def subtract(a: int, b: int):
    return {"result": a - b}

@app.get("/multiply/{a}/{b}")
def multiply(a: int, b: int):
    return {"result": a * b}

@app.get("/divide/{a}/{b}")
def divide(a: int, b: int):
    if b == 0:
        return JSONResponse(content={"error": "Cannot divide by zero"}, status_code=400)
    return {"result": a / b}