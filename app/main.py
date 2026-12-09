from datetime import datetime, timezone

from bson import ObjectId
from fastapi import Depends, FastAPI, HTTPException, Path, status
from pymongo import ReturnDocument

from .database import articulos
from .schemas import ArticuloCreate, ArticuloOut, ArticuloUpdate

app = FastAPI(title="API de Artículos", version="1.0.0")

NO_ENCONTRADO = {404: {"description": "Artículo no encontrado o inactivo"}}


def ahora() -> datetime:
    return datetime.now(timezone.utc)


def object_id_valido(
    id: str = Path(..., description="ObjectId de MongoDB (24 hex)")
) -> ObjectId:
    """Valida el id de la ruta: si no es un ObjectId válido -> 422 (no 500)."""
    if len(id) != 24 or not ObjectId.is_valid(id):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="El id no es un ObjectId válido",
        )
    return ObjectId(id)


def a_salida(doc: dict) -> ArticuloOut:
    doc = dict(doc)
    doc["id"] = str(doc.pop("_id"))
    return ArticuloOut(**doc)


def o_404(doc: dict | None) -> dict:
    if doc is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Artículo no encontrado",
        )
    return doc


@app.post("/articulos", response_model=ArticuloOut, status_code=status.HTTP_201_CREATED)
def crear_articulo(datos: ArticuloCreate):
    ts = ahora()
    doc = {
        **datos.model_dump(),
        "fecha_creacion": ts,
        "fecha_modificacion": ts,  # igual a fecha_creacion al crear
        "activo": True,
    }
    doc["_id"] = articulos.insert_one(doc).inserted_id
    return a_salida(doc)


@app.get("/articulos", response_model=list[ArticuloOut])
def listar_articulos():
    return [a_salida(d) for d in articulos.find({"activo": True})]


@app.get("/articulos/{id}", response_model=ArticuloOut, responses=NO_ENCONTRADO)
def obtener_articulo(oid: ObjectId = Depends(object_id_valido)):
    return a_salida(o_404(articulos.find_one({"_id": oid, "activo": True})))


@app.put("/articulos/{id}", response_model=ArticuloOut, responses=NO_ENCONTRADO)
def reemplazar_articulo(
    datos: ArticuloUpdate, oid: ObjectId = Depends(object_id_valido)
):
    doc = articulos.find_one_and_update(
        {"_id": oid, "activo": True},  # sobre inactivo -> 404
        {"$set": {**datos.model_dump(), "fecha_modificacion": ahora()}},
        return_document=ReturnDocument.AFTER,
    )
    return a_salida(o_404(doc))


@app.delete("/articulos/{id}", response_model=ArticuloOut, responses=NO_ENCONTRADO)
def baja_logica_articulo(oid: ObjectId = Depends(object_id_valido)):
    doc = articulos.find_one_and_update(
        {"_id": oid, "activo": True},
        {"$set": {"activo": False, "fecha_modificacion": ahora()}},
        return_document=ReturnDocument.AFTER,
    )
    return a_salida(o_404(doc))
