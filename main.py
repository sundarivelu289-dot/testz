from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Example data model
class Item(BaseModel):
    name: str
    price: float
    description: str | None = None

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI!"}

# Example endpoint: GET
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}

# Example endpoint: POST
@app.post("/items/")
def create_item(item: Item):
    return {"message": "Item created successfully", "item": item}


#mykykykcykiy,vykjm