from fastapi import APIRouter, HTTPException, Path, Query, status
from typing import List, Optional
from . import schemas, services

router = APIRouter(prefix="/clientes", tags=["Clientes"])


# ---------------------------------------------------------
# Método: POST | Endpoint: /clientes | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.ClienteRead, status_code=status.HTTP_201_CREATED
                                            # se utiliza para devolver el codigo correcto tras una creacion exitosa
)
def creacion_cliente(cliente: schemas.ClienteCreate):
    return services.crear(cliente)

# ---------------------------------------------------------
# Método: GET | Endpoint: /clientes/{id} | Estado: 200 OK
# ---------------------------------------------------------

# Listado de clientes
@router.get(
    "/", response_model=List[schemas.ClienteRead], status_code=status.HTTP_200_OK
)
def listar_clientes(skip: int = Query(0, ge=0), limit: int = Query(10, le=50),activo: Optional[bool] = None):
    return services.obtener_clientes(skip, limit,activo)



# mostrar detalles de un cliente especifico
@router.get(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)

def detalle_cliente(id: int = Path(..., gt=0)):
    cliente = services.obtener_por_id(id)
    if not cliente:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No se encuentro el Cliente"
        )
    return cliente

# ---------------------------------------------------------
# Método: PUT | Endpoint: /cliente/{id} | Estado: 200 OK
# ---------------------------------------------------------


# actializacion del cliente
@router.put(
    "/{id}", response_model=schemas.ClienteRead, status_code=status.HTTP_200_OK
)
def actualizar_cliente(cliente: schemas.ClienteUpdate, id: int = Path(..., gt=0)):
    actualizado = services.actualizar_cliente(id, cliente)
    if not actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No se encuentro el Cliente"
        )
    return actualizado


# ---------------------------------------------------------
# Método: PATCH | Endpoint: /clientes/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------

# eliminacion del cliente
@router.patch(
    "/{id}/desactivar",
    response_model=schemas.ClienteRead,
    status_code=status.HTTP_200_OK,
)
def desactivar_cliente(id: int = Path(..., gt=0)):
    desactivado = services.desactivar(id)
    if not desactivado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="No se encuentro el Cliente"
        )
    return desactivado
