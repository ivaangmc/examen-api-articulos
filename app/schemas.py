from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArticuloBase(BaseModel):
    # Si el cliente envía fechas, activo u otros campos extra, se ignoran.
    model_config = ConfigDict(extra="ignore")

    nombre: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=1, max_length=500)
    precio: float = Field(..., gt=0, allow_inf_nan=False)


class ArticuloCreate(ArticuloBase):
    """Body de POST /articulos."""


class ArticuloUpdate(ArticuloBase):
    """Body de PUT /articulos/{id}: reemplaza los tres campos."""


class ArticuloOut(ArticuloBase):
    id: str
    fecha_creacion: datetime
    fecha_modificacion: datetime
    activo: bool
