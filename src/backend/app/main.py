from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.routers import auth, users

app = FastAPI(title="Admisiones EDEM · Hola mundo")
app.include_router(auth.router)
app.include_router(users.router)


@app.exception_handler(NotImplementedError)
def not_implemented(request: Request, exc: NotImplementedError):
    """Responde 501 en los endpoints que todavía son un esqueleto."""
    return JSONResponse(status_code=501, content={"detail": "Pendiente de implementar"})


@app.exception_handler(RequestValidationError)
def validation_error(request: Request, exc: RequestValidationError):
    """Quita de los 422 los datos enviados, para no devolver contraseñas."""
    errors = [{key: e[key] for key in ("type", "loc", "msg")} for e in exc.errors()]
    return JSONResponse(status_code=422, content={"detail": errors})


@app.get("/api/health")
def health():
    """Comprueba que la API está levantada."""
    return {"estado": "ok"}


# @app.get("/api/saludo")
# def saludo():
#     """Lee el saludo guardado en PostgreSQL."""
#     with psycopg.connect(DATABASE_URL) as conn:
#         fila = conn.execute(
#             "SELECT mensaje FROM saludos ORDER BY id LIMIT 1"
#         ).fetchone()
#     return {"mensaje": fila[0] if fila else "La tabla de saludos está vacía"}
