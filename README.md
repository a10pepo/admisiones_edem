# Proyecto de Admisiones
Proyecto para la gestión del proceso de admisiones en EDEM

> **Estado:** Sprint 1, montaje del proyecto (repositorio, proceso de trabajo, CI y tecnologías).
> La solución concreta todavía la tiene que decidir el departamento de producto; las secciones marcadas como *provisional* se actualizarán cuando haya decisión.

## Índice
- [Proyecto de Admisiones](#proyecto-de-admisiones)
  - [Índice](#índice)
  - [Objetivo y alcance](#objetivo-y-alcance)
  - [Diagrama funcional](#diagrama-funcional)
  - [Estructura del repositorio](#estructura-del-repositorio)
  - [Tecnologías](#tecnologías)
  - [Arrancar en local](#arrancar-en-local)
  - [Cómo contribuir](#cómo-contribuir)
  - [Integración continua (CI)](#integración-continua-ci)
  - [Equipos](#equipos)

## Objetivo y alcance

*Provisional, pendiente de la decisión de producto y de las conclusiones del research.*

**Objetivo:** mejorar el proceso de admisiones de EDEM para los candidatos y para el equipo de admisiones, apoyándonos en datos e IA.

**Dentro del alcance del Sprint 1:**
- Repositorio organizado por áreas, con responsables por carpeta.
- Proceso de trabajo con ramas y Pull Requests documentado.
- Integración continua con comprobaciones de formato, seguridad, tests e integración (por ahora vacías).
- Selección de tecnologías y una demo que prueba que funcionan juntas.

**Fuera del alcance del Sprint 1:**
- Funcionalidades del producto (se definirán cuando producto decida la solución).
- Despliegue en la nube y datos reales de candidatos.

## Diagrama funcional

*Provisional: recorrido general de un candidato, a validar con el research y con el departamento de admisiones.*

```mermaid
flowchart LR
    A[Interés<br/>el candidato conoce EDEM] --> B[Solicitud<br/>envía sus datos y documentos]
    B --> C[Evaluación<br/>el equipo de admisiones la revisa]
    C --> D{Decisión}
    D -- Admitido --> E[Matrícula]
    D -- No admitido --> F[Comunicación al candidato]

    subgraph Sistema
        W[src/frontend<br/>web] --> API[src/backend<br/>API] --> DB[(Base de datos)]
        API --> IA[src/ai<br/>modelos]
        DB --> DT[src/data<br/>análisis]
    end
```

## Estructura del repositorio

Monorepo: el código de cada área vive dentro de `src/` y la documentación queda fuera ([ADR 0001](architecture/adr/0001-estructura-del-repositorio.md)):

| Carpeta | Contenido |
|---|---|
| [`src/frontend/`](src/frontend/) | Aplicación web (React + Vite) |
| [`src/backend/`](src/backend/) | API (Python 3.12 + FastAPI) y esquema de la base de datos |
| [`src/data/`](src/data/) | Trabajo del equipo de Data |
| [`src/ai/`](src/ai/) | Trabajo del equipo de IA |
| [`architecture/`](architecture/) | Decisiones de arquitectura (ADR) y diagramas |
| [`docs/`](docs/) | Documentación del proyecto (por ejemplo, el [CI](docs/ci.md)) |
| [`.github/`](.github/) | Workflows de CI, plantilla de PR y `CODEOWNERS` |

Cada carpeta tiene su propio `README.md` con más detalle.

> ⚠️ No se suben al repositorio datos reales ni datos personales.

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

**Criterios para añadir una tecnología nueva:**
1. Resuelve una necesidad que no cubren las actuales.
2. Es gratuita, entra en el presupuesto de GCP o la aprueba el cliente.
3. Al menos dos personas del equipo saben usarla o se comprometen a aprenderla.
4. Se propone en una Discussion y se añade a esta tabla antes de usarla.

## Arrancar en local

El código de `src/frontend/` y `src/backend/` es, por ahora, una **demo «hola mundo»** que prueba que las tecnologías funcionan juntas: la web muestra un saludo que la API lee de PostgreSQL.

```mermaid
flowchart LR
    U[Navegador] --> F[frontend<br/>React + Vite · :5173]
    F -- /api --> B[backend<br/>FastAPI · :8000]
    B -- SQL --> D[(PostgreSQL · :5432)]
```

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

## Cómo contribuir

El proceso completo está en [`CONTRIBUTING.md`](CONTRIBUTING.md). En resumen:

- **Ramas permanentes:** `develop` (integración) → `main` (producción, rama por defecto). Solo reciben cambios por Pull Request.
- **Ramas de trabajo:** salen de `develop` y siguen el formato `tipo/<nº-issue>-descripcion` (`feature/`, `fix/`, `docs/`, `chore/`).
- **Aprobaciones:** 1 code owner hacia `develop` y 2 en la promoción `develop` → `main` (una del profesor). Nadie aprueba su propia PR.
- **Merge:** squash hacia `develop`; merge commit en la promoción a `main`.
- **Issues:** la PR lleva `Closes #N` en la descripción; la issue se cierra sola cuando el cambio llega a `main`.

Los responsables de cada carpeta se definen en `.github/CODEOWNERS`.

## Integración continua (CI)

Cada push y cada PR hacia `develop` o `main` ejecuta el workflow de GitHub Actions ([`ci.yml`](.github/workflows/ci.yml)), que comprueba formato, seguridad, tests e integración con Docker Compose y publica el resultado en la PR. En el Sprint 1 la mayoría de comprobaciones están vacías y se irán completando. Detalle en [`docs/ci.md`](docs/ci.md).

## Equipos

La composición de los equipos está en [`EQUIPOS.md`](EQUIPOS.md).
