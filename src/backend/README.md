# Backend

API y lógica de negocio del Proyecto de Admisiones de EDEM, desarrollada con **Python 3.12** y ejecutada con **Docker**.

Por ahora contiene la **demo de tecnologías** (hola mundo).

## Contenido

```
src/backend/
├── app/main.py        # API (FastAPI)
├── db/init.sql        # Esquema inicial de la base de datos (PostgreSQL)
├── Dockerfile
└── requirements.txt
```

## Arrancar en local

Desde la **raíz del repo** (levanta base de datos, backend y frontend):

```bash
docker compose up --build
```

| Endpoint | Qué hace |
|---|---|
| `GET /api/health` | Comprueba que la API está levantada |
| `GET /api/saludo` | Devuelve el saludo guardado en PostgreSQL |
| `/docs` | Documentación interactiva de la API |

La API queda en http://localhost:8000.

`db/init.sql` solo se ejecuta la primera vez que se crea la base de datos. Para volver a aplicarlo: `docker compose down -v`.
