import os

import psycopg
from fastapi import FastAPI

DATABASE_URL = os.environ["DATABASE_URL"]

app = FastAPI(title="Admisiones EDEM · Hola mundo")


@app.get("/api/health")
def health():
    """Comprueba que la API está levantada."""
    return {"estado": "ok"}


@app.get("/api/saludo")
def saludo():
    """Lee el saludo guardado en PostgreSQL."""
    with psycopg.connect(DATABASE_URL) as conn:
        fila = conn.execute(
            "SELECT mensaje FROM saludos ORDER BY id LIMIT 1"
        ).fetchone()
    return {"mensaje": fila[0] if fila else "La tabla de saludos está vacía"}
