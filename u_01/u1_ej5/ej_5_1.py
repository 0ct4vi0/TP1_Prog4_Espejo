from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI()

 
# La metadata que se pase despues del primer parametro  es metadata para
# FastApi, lo que le va a servir para:

#   -Identificar que parametro es( si es tipo Query,Path,Hearder,Body) 
#   -Aplicar validaciones automaticamente
#   -Generar OpenApi

# La metadata es informacion adicional que describe las 
# restricciones, el origen y representacion de un dato 

# Mientras el Tipo de Dato le dice a python que es (int, bool, str,etc),
# La Metadata le indica a las herramientas como deben procesarlo

@app.get("/items/")
async def read_items(
    #           primer parametro |  Metadata adicional
    q: Annotated[str | None, Query(min_length=3, max_length=50)] = None,
):
    results = {"items": [{"item_id": "Foo"}, {"item_id": "Bar"}]}
    if q:
        results.update({"q": q})
    return results