from typing import List, Optional
from fastapi import HTTPException
from .schemas import ClienteCreate, ClienteRead,ClienteUpdate

db_clientes: List[ClienteRead] = []
id_counter = 1


def crear(data: ClienteCreate) -> ClienteRead:
    global id_counter
    
    for c in db_clientes:
        if c.dni == data.dni:
            raise HTTPException(400, "DNI ya registrado")
    
    nuevo = ClienteRead(id=id_counter, **data.model_dump())
    db_clientes.append(nuevo)
    id_counter += 1
    return nuevo


def obtener_clientes(skip: int, limit: int,activo:bool) -> List[ClienteRead]:
        clientes = db_clientes
        if activo is not None:
            clientes = [c for c in clientes if c.activo == activo]
            
        return clientes[skip : skip + limit]


def obtener_por_id(id: int) -> Optional[ClienteRead]:
    for c in db_clientes:
        if c.id == id:
            return c
    return None


def actualizar_cliente(id: int, data: ClienteUpdate) -> Optional[ClienteRead]:
    for index, c in enumerate(db_clientes):
        if c.id == id:
            datos = c.model_dump()
            datos.update(data.model_dump(exclude_unset=True))
            cliente_actualizado = ClienteRead(**datos)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None



def desactivar(id: int) -> Optional[ClienteRead]:
    # Borrado lógico: Solo altera el estado 'activo'
    for index, c in enumerate(db_clientes):
        if c.id == id:
            c_dict = c.model_dump()
            c_dict["activo"] = False
            cliente_actualizado = ClienteRead(**c_dict)
            db_clientes[index] = cliente_actualizado
            return cliente_actualizado
    return None
