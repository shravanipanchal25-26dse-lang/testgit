from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
    name: str
    price:float

# temp storage
items = {}

#create
@app.post("/items/")
async def create_iteam(item: Item):
    item_id = len(items)+1
    items[item_id] = item
    return {"id":item_id, "item":item}

#read
@app.get("/items/{item_id}")
async def read_item(item_id: int):
    return items.get(item_id, {"error" :"item not found"})

#update
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    if item_id in items:
        items[item_id]= item
        return{"message ": "item updated", "item":item}
    return {"error" :"item not found"}


#delete
@app.delete("/items/{item_id}")
async def delete_item(item_id:int):
    if item_id in items:
        delete_item = items.pop(item_id)
        return {"message":"item deleted", "item": delete_item}
    return {"error" :"item not found"}

