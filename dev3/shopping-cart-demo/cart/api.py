from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Cart API", version="0.1.0")
CART: Dict[str, Dict] = {}

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Item(BaseModel):
    id: str
    name: str
    price: float
    qty: int = 1

@app.get("/items")
def list_items():
    return {"items": list(CART.values())}

@app.post("/add")
def add_item(item: Item):
    CART[item.id] = CART.get(item.id, {"id": item.id, "name": item.name, "price": item.price, "qty": 0})
    CART[item.id]["qty"] += item.qty
    return {"ok": True, "items": list(CART.values())}

@app.post("/remove")
def remove_item(item: Item):
    if item.id in CART:
        CART[item.id]["qty"] -= item.qty
        if CART[item.id]["qty"] <= 0:
            CART.pop(item.id, None)
    return {"ok": True, "items": list(CART.values())}

@app.post("/clear")
def clear_cart():
    CART.clear()
    return {"ok": True, "items": []}
