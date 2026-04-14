from pydantic import BaseModel, Field
from typing import Optional


class ClienteBase(BaseModel):
    nombre: str = Field(..., example="Octavio")
    apellido: str = Field(...,example="Rolon Hernandez")
    dni: str =Field(..., min_length=7, max_length=15,example="22100034")
    correo_electronico:str=Field(...,example="otto@gmail.com")
    activo: bool = True

class ClienteCreate(ClienteBase):
     contrasena: str = Field(...,min_length=6, max_length=20,example="123456")


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    dni: Optional[str] = None
    correo_electronico: Optional[str] = None
    contrasena: Optional[str] = Field(None, min_length=6, max_length=20)
    activo: Optional[bool] = None


class ClienteRead(ClienteBase):
    id: int  # Contrato de salida: siempre incluye el ID generado

