# API REST de Artículos (FastAPI + MongoDB)

CRUD de artículos con borrado lógico (`activo = False`).

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Configuración

La conexión a MongoDB se lee de variables de entorno (sin credenciales en el código):

```bash
export MONGODB_URI="mongodb://localhost:27017"   # Windows (PowerShell): $env:MONGODB_URI="..."
export MONGODB_DB="examen_articulos"             # opcional
```

## Ejecución

```bash
uvicorn app.main:app --reload
```

Documentación automática: http://127.0.0.1:8000/docs

## Endpoints

| Método | Ruta | Códigos |
|---|---|---|
| POST | /articulos | 201, 422 |
| GET | /articulos | 200 |
| GET | /articulos/{id} | 200, 404, 422 |
| PUT | /articulos/{id} | 200, 404, 422 |
| DELETE | /articulos/{id} | 200, 404, 422 |
