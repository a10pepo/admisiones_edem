"""Configuración común de los tests del backend.

Los tests usan un PostgreSQL real (no mocks) con el esquema de db/init.sql.
Se ejecutan SIEMPRE contra una base de datos dedicada cuyo nombre termina en
``_test``: antes de cada test se vacían las tablas, así que nunca deben apuntar
a la base de datos de desarrollo.
"""

import os
from pathlib import Path

import psycopg
import pytest
from fastapi.testclient import TestClient
from psycopg import sql
from psycopg.conninfo import conninfo_to_dict, make_conninfo
from psycopg.rows import dict_row

DEFAULT_TEST_DATABASE_URL = (
    "postgresql://admisiones:admisiones@localhost:5432/admisiones_test"
)
INIT_SQL = Path(__file__).resolve().parents[1] / "db" / "init.sql"
TABLES = ("interviews", "applications", "candidates", "programs", "users")

TEST_DATABASE_URL = os.environ.get("TEST_DATABASE_URL", DEFAULT_TEST_DATABASE_URL)
TEST_DATABASE_NAME = conninfo_to_dict(TEST_DATABASE_URL)["dbname"]

if not TEST_DATABASE_NAME.endswith("_test"):
    raise RuntimeError(
        f"TEST_DATABASE_URL apunta a '{TEST_DATABASE_NAME}': los tests borran los "
        "datos, así que el nombre de la base de datos debe terminar en '_test'."
    )

# Se fuerza (no se usa setdefault) para que la app nunca llegue a otra base de
# datos. Debe hacerse antes de importar `app`, que lee estas variables al cargar.
os.environ["DATABASE_URL"] = TEST_DATABASE_URL
os.environ["JWT_SECRET"] = "clave-solo-para-tests-" + "x" * 32


def _create_database_if_missing() -> None:
    """Crea la base de datos de test si no existe (conectando a `postgres`)."""
    admin_url = make_conninfo(TEST_DATABASE_URL, dbname="postgres")
    with psycopg.connect(admin_url, autocommit=True) as conn:
        exists = conn.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s", (TEST_DATABASE_NAME,)
        ).fetchone()
        if not exists:
            conn.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(TEST_DATABASE_NAME))
            )


@pytest.fixture(scope="session", autouse=True)
def database() -> None:
    """Deja la base de test con el esquema de db/init.sql, desde cero."""
    _create_database_if_missing()
    with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as conn:
        conn.execute("DROP SCHEMA public CASCADE")
        conn.execute("CREATE SCHEMA public")
        conn.execute(INIT_SQL.read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def clean_tables(database: None) -> None:
    """Vacía todas las tablas antes de cada test para que sean independientes."""
    with psycopg.connect(TEST_DATABASE_URL, autocommit=True) as conn:
        conn.execute(f"TRUNCATE {', '.join(TABLES)} RESTART IDENTITY CASCADE")


@pytest.fixture
def db():
    """Conexión para comprobar directamente el contenido de la base de datos."""
    with psycopg.connect(TEST_DATABASE_URL, row_factory=dict_row) as conn:
        yield conn


@pytest.fixture
def client() -> TestClient:
    from app.main import app

    return TestClient(app)
