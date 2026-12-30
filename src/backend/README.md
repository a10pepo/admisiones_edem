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
├── tests/             # Tests (pytest)
├── pytest.ini         # Configuración de pytest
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
| `POST /api/auth/register` | Registra un candidato con email y contraseña (`201`, `401` si el email ya existe, `422` si los datos no son válidos) |
| `POST /api/auth/login` | Inicia sesión con email y contraseña, y devuelve un token JWT que caduca a los 30 minutos (`401` si las credenciales no son correctas, `422` si los datos no son válidos) |
| `GET /api/users` | Lista todos los usuarios (*esqueleto*) |
| `GET /api/users/{user_id}` | Devuelve un usuario (*esqueleto*) |
| `PUT /api/users/{user_id}` | Actualiza un usuario (*esqueleto*) |
| `DELETE /api/users/{user_id}` | Da de baja a un usuario (*esqueleto*) |
| `/docs` | Documentación interactiva de la API |

Los endpoints marcados como *esqueleto* exigen un token Bearer y responden `501` hasta que se implementen.

La API queda en http://localhost:8000.

`db/init.sql` solo se ejecuta la primera vez que se crea la base de datos. Para volver a aplicarlo: `docker compose down -v`.

## Tests

Los tests (pytest) están en `tests/` y se ejecutan contra un PostgreSQL real. Usan una base de datos aparte, `admisiones_test`, que crean si no existe. Antes de cada test vacían sus tablas, así que la base de datos de desarrollo no se toca.

Desde la **raíz del repo**, con la base de datos levantada (`docker compose up --build db back`):

```bash
docker compose run --rm -v ./src/backend:/app -e TEST_DATABASE_URL=postgresql://admisiones:admisiones@db:5432/admisiones_test back pytest
```

El volumen monta el código local en el contenedor, así que los cambios en los tests se aplican sin reconstruir la imagen.

La variable `TEST_DATABASE_URL` indica la base de datos de los tests (por defecto, `postgresql://admisiones:admisiones@localhost:5432/admisiones_test`). Su nombre debe terminar en `_test`: si no, los tests se niegan a arrancar.

El CI ejecuta estos mismos tests en cada push y PR (ver [docs/ci.md](../../docs/ci.md)).
