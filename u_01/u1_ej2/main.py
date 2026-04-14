# Ejercicio 2-1 unidad 1

from fastapi import FastAPI
from enum import Enum
app = FastAPI()

@app.get("/items/{item_id}")
async def read_item(item_id:int):
    return{"item_id": item_id}

# Las operaciones Path siguen un orden, primero van las 
# peticiones generales y luego van las peticiones especificas

# Peticion general
@app.get("/user/me")
async def read_user_me():
    return{"user_id": "current"}

# # Peticion especifica
@app.get("/user/{user_id}")
async def read_user(user_id: str):
    return{"user_id": user_id}

class ModelName(str, Enum):
    alexnet = "alexnet"
    resent = "resent"
    lenet = "lenet"

@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    return{"model_name":model_name}