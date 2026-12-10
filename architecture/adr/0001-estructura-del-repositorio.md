# ADR 0001: Estructura del repositorio

**Estado:** Aceptada

## Contexto

En el proyecto trabajan varios equipos (desarrollo frontend, backend, Data e IA) sobre un mismo repositorio. Las normas de PR exigen la aprobación de un code owner de la carpeta afectada (`.github/CODEOWNERS`).

## Decisión

Se usa un único repositorio (monorepo). El código de cada área vive dentro de `src/` y la documentación queda fuera, en su propia carpeta:

| Carpeta | Contenido |
|---|---|
| `src/frontend/` | Aplicación web (React). |
| `src/backend/` | API (Python 3.12 + Docker). |
| `src/data/` | Trabajo del equipo de Data. |
| `src/ai/` | Trabajo del equipo de IA. |
| `architecture/` | Documentación de arquitectura (ADR y diagramas). |

El código se agrupa en `src/` para separar el código de la documentación.

## Consecuencias

- Cada equipo trabaja en su carpeta de `src/` y organiza su contenido interno.
- `CODEOWNERS` puede asignar revisores por carpeta.
- El CI puede ejecutar comprobaciones separadas para cada área.
