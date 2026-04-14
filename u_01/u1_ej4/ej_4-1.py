# Ejercicio 3-1 unidad 1

from fastapi import FastAPI
from pydantic import BaseModel

# Modelo Pydantic (Item)
class Item(BaseModel):
    name: str #OBLIGATORIO
    description: str | None = None #OPCIONAL
    price: float #OBLIGATORIO
    tax: float | None = None #OPCIONAL

#Esto se utiliza cuando queremos hacer:
#   POST
#   PUT
#   PATCH

app = FastAPI()

@app.post("/items/")

#Parámetro item: Item (modelo pydantic)

async def create_item(item: Item):

#   Response

    return item