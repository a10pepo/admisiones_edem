# ADR 0001: Estructura del repositorio

**Estado:** Aceptada

## Contexto

En el proyecto trabajan varios equipos (desarrollo frontend, backend, Data e IA) sobre un mismo repositorio. Las normas de PR exigen la aprobación de un code owner de la carpeta afectada (`.github/CODEOWNERS`).

## Decisión

Se usa un único repositorio (monorepo) con una carpeta raíz por área:

| Carpeta | Contenido |
|---|---|
| `frontend/` | Aplicación web (React). |
| `backend/` | API (Python 3.12 + Docker). |
| `data/` | Trabajo del equipo de Data. |
| `ai/` | Trabajo del equipo de IA. |
| `architecture/` | Documentación de arquitectura (ADR y diagramas). |

## Consecuencias

- Cada equipo trabaja en su carpeta y organiza su contenido interno.
- `CODEOWNERS` puede asignar revisores por carpeta.
- El CI puede ejecutar comprobaciones separadas para cada área.
