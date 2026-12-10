# Proyecto de Admisiones
Proyecto para la gestión del proceso de admisiones en EDEM

## Tecnologías

> ⚠️ **Propuesta inicial.** Las tecnologías pueden cambiar según los requisitos del departamento
> de admisiones (sistemas que ya usan, integraciones, presupuesto o protección de datos).
> Cualquier cambio se propone antes en una Discussion.

| Capa | Tecnología | Por qué | Condiciones de uso |
|---|---|---|---|
| Lenguaje (backend) | Python 3.12 | Lo dominamos todos en el máster y tiene librerías para datos e IA | Una única versión fijada en el proyecto; dependencias declaradas en `requirements.txt` o `pyproject.toml` |
| API | FastAPI | Sencilla, rápida y genera la documentación de la API automáticamente | Cada endpoint valida sus datos de entrada y está documentado; sin lógica de negocio en las rutas |
| Frontend | React + Vite | Estándar para interfaces web, con mucha documentación; Vite arranca y recarga muy rápido | Componentes pequeños y reutilizables; las llamadas a la API se hacen siempre a `/api` |
| Base de datos | PostgreSQL | Los datos de candidatos son estructurados y relacionales; es estándar y gratuita | Los cambios de esquema se hacen solo mediante migraciones; nunca datos reales en el repo |
| Contenedores | Docker + Docker Compose | Mismo entorno para todos, en local y en la nube | Cada servicio con su `Dockerfile`; el proyecto arranca en local con un solo comando |
| Nube | Google Cloud (GCP) | Plataforma elegida para el proyecto y conocida en el máster | Todos los recursos en una región europea (`europe-southwest1`, Madrid) por protección de datos; acceso con permisos mínimos por persona |
| Ejecución del backend | Cloud Run | Despliega directamente los contenedores Docker y escala solo, sin gestionar servidores | Solo se despliegan imágenes que han pasado el CI |
| Base de datos en la nube | Cloud SQL (PostgreSQL) | La misma base de datos que en local, gestionada por Google (copias de seguridad y parches) | Sin acceso público; solo se conecta el backend |
| Imágenes | Artifact Registry | Guarda las imágenes Docker dentro del mismo proyecto de GCP | Cada imagen etiquetada con la versión o el commit |
| Credenciales | Secret Manager | Guarda contraseñas y claves fuera del código | Ningún secreto en el repo ni escrito en el código |
| Integración continua (CI) | GitHub Actions | Integrada en el repo, sin herramientas externas | Toda PR pasa formato, seguridad y tests antes del merge |
| Despliegue continuo (CD) | GitHub Actions → Cloud Run | Mismo sistema que el CI; despliega solo lo que se ha integrado | *Pendiente para un sprint posterior* |
| Formato | Ruff | Formateo y linter de Python en una sola herramienta, muy rápida | Configuración común en el repo; el CI falla si el código no la cumple |
| Seguridad | pip-audit + Dependabot | Detectan dependencias con vulnerabilidades conocidas | Las vulnerabilidades críticas se corrigen antes del merge |
| Tests | pytest | Estándar en Python y fácil de aprender | Cada funcionalidad nueva lleva al menos un test |
| Diagramas | Mermaid | Se escribe en Markdown y GitHub lo dibuja directamente | Los diagramas viven en el repo como texto, no como imágenes sueltas |

### Criterios para añadir una tecnología nueva
1. Resuelve una necesidad que no cubren las actuales.
2. Es gratuita, entra en el presupuesto de GCP o la aprueba el cliente.
3. Al menos dos personas del equipo saben usarla o se comprometen a aprenderla.
4. Se propone en una Discussion y se añade a esta tabla antes de usarla.

### Demo: hola mundo con estas tecnologías

```mermaid
flowchart LR
    U[Navegador] --> F[frontend<br/>React + Vite · :5173]
    F -- /api --> B[backend<br/>FastAPI · :8000]
    B -- SQL --> D[(PostgreSQL · :5432)]
```

El código de `src/frontend/` y `src/backend/` es, por ahora, una demo mínima que prueba que las tecnologías funcionan juntas: la web muestra un saludo que la API lee de PostgreSQL.

**Requisito:** Docker Desktop (o Docker + Docker Compose).

```bash
docker compose up --build
```

| Servicio | URL |
|---|---|
| Web (React) | http://localhost:5173 |
| API (FastAPI) | http://localhost:8000/api/saludo |
| Documentación de la API | http://localhost:8000/docs |

Para pararlo: `docker compose down` (con `-v` se borran también los datos de la base de datos).
Las credenciales por defecto (`admisiones` / `admisiones`) son solo para local; para cambiarlas, copia `.env.example` como `.env`.
