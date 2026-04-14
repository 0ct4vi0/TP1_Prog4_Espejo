# Ejercicio 1 unidad 1

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return{"message": "hola mundo"}

@app.get("/ping")
async def ping():
    return{"status": "ok", "ts": "2026-03-31"}