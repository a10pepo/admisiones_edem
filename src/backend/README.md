# Backend

API y lógica de negocio del Proyecto de Admisiones de EDEM, desarrollada con **Python 3.12** y ejecutada con **Docker**.

Por ahora contiene la **demo de tecnologías** (hola mundo).

## Contenido

```
src/backend/
├── app/main.py        # API (FastAPI)
├── app/routers/       # Endpoints (auth, users), sin lógica de negocio
├── app/services/      # Lógica de negocio
├── app/repositories/  # Consultas SQL
├── app/database.py    # Conexión a PostgreSQL
├── app/schemas.py     # Datos de entrada y salida
├── app/security.py    # Hash de contraseñas (Argon2) y tokens (JWT)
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
| `POST /api/auth/register` | Registra un candidato con email y contraseña (`201`, `409` si el email ya existe, `422` si los datos no son válidos) |
| `POST /api/auth/login` | Inicia sesión con email y contraseña, y devuelve un token JWT que caduca a los 30 minutos (`401` si las credenciales no son correctas, `422` si los datos no son válidos) |
| `GET /api/users` | Lista todos los usuarios (*esqueleto*) |
| `GET /api/users/{user_id}` | Devuelve un usuario (*esqueleto*) |
| `PUT /api/users/{user_id}` | Actualiza un usuario (*esqueleto*) |
| `DELETE /api/users/{user_id}` | Da de baja a un usuario (*esqueleto*) |
| `/docs` | Documentación interactiva de la API |

Los endpoints marcados como *esqueleto* exigen un token Bearer y responden `501` hasta que se implementen.

La API queda en http://localhost:8000.

`db/init.sql` solo se ejecuta la primera vez que se crea la base de datos. Para volver a aplicarlo: `docker compose down -v`.
