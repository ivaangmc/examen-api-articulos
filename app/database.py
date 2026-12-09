import os

from pymongo import MongoClient
from pymongo.collection import Collection

MONGODB_URI = os.getenv("MONGODB_URI")
MONGODB_DB = os.getenv("MONGODB_DB", "examen_articulos")

if not MONGODB_URI:
    raise RuntimeError(
        "Falta la variable de entorno MONGODB_URI (ver README.md)."
    )

# tz_aware=True: las fechas leídas de Mongo vuelven con zona horaria (UTC)
client = MongoClient(MONGODB_URI, tz_aware=True)
db = client[MONGODB_DB]
articulos: Collection = db["articulos"]
