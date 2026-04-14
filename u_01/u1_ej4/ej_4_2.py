from fastapi import FastAPI
from pydantic import BaseModel


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None


app = FastAPI()



@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item, q: str | None = None):
    result = {"item_id": item_id, **item.model_dump()}
    if q:
        # actualiza con una query optativa
        result.update({"q": q})
    return result

# metodo PUT actualiza un objeto
@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    # con las ** al inicio va a incorporar la clave valor de un diccionario dentro de otro
    return {"item_id": item_id, **item.model_dump()}
  

# metodo POST crea un objeto
@app.post("/items/")
async def create_item(item: Item):
    # el metodo model_dump convierte a diccionario lo que recibe como JSON
    item_dict = item.model_dump()
    # si item.rax no es nulo
    if item.tax is not None:
        # calcula el precio mas el impuesto
        price_with_tax = item.price + item.tax
        # agrega al diccionario original el precio con el impuesto
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


# Path Param:si el nombre del parametro aparece en la ruta, FastApi lo toma del path:
# ej: "/items/{item_id}"

# Request Body: si el parametro aparece con el modelo Pydantic, FA lo toma como un json
#  ej: item: Item

# Query Param: si el parametro es un tipo simple y no esta en la ruta (o aparece detras del ?)
# ej: q: str |  None = None (opcional)