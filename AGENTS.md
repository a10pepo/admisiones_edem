# AGENTS.md

Instrucciones para agentes de IA que trabajen en este repositorio (Proyecto de Admisiones de EDEM). Las reglas completas están en [CONTRIBUTING.md](CONTRIBUTING.md); este resumen es de lectura obligatoria antes de proponer o hacer cambios.

## Estructura del repo

| Carpeta | Contenido |
|---|---|
| `frontend/` | Frontend |
| `backend/` | Backend |
| `data/` | Equipo de Data |
| `ai/` | Equipo de IA |
| `architecture/` | ADR y diagramas |

Las tecnologías de cada área pueden cambiar: consultar siempre el `README.md` de la carpeta correspondiente y no darlas por supuestas. Los responsables de cada carpeta están en `.github/CODEOWNERS`.

## Comportamiento de los agentes

- **No hacer commits ni push sin autorización** expresa de la persona responsable.
- **No modificar directamente las ramas permanentes** (`develop` y `main`): todo cambio va en una rama de trabajo y entra por pull request.
- **No instalar ni añadir dependencias sin justificarlo** (para qué se necesita y por qué no basta lo que ya hay) y sin que lo apruebe una persona.
- **Ejecutar las pruebas correspondientes** antes de entregar cambios, e indicar en la PR qué se ha ejecutado y el resultado. Si no hay pruebas aplicables, decirlo explícitamente.
- No subir credenciales, tokens ni datos personales. Usar `.env` (fuera del repo) y un `.env.example` sin valores reales.
- No modificar `.github/CODEOWNERS` ni la configuración de CI sin una issue que lo pida.
- No mezclar cambios no relacionados en una misma PR.
- Ante la duda sobre una regla, consultar `CONTRIBUTING.md` en lugar de suponer.

## Ramas y commits

- Ramas permanentes: `develop` (integración) y `main` (producción).
- Toda rama de trabajo sale de `develop` y se llama `tipo/<nº-issue>-descripcion-corta`, en minúsculas y con guiones.
- Prefijos válidos: `feature/`, `fix/`, `docs/`, `chore/`. No usar `hotfix/`.
- Una rama por tarea y un solo tipo de cambio por rama.
- Commits con mensajes descriptivos y en español (`añade README de backend`), cada uno con un cambio completo y aislado.

## Pull requests

- Destino: `develop`. Solo `develop` se promociona a `main`.
- Rellenar la plantilla de PR (`.github/pull_request_template.md`).
- La descripción debe incluir `Closes #N` (issue relacionada), escrito en el texto de la descripción.
- Aprobaciones: 1 en PR hacia `develop`. En `develop` → `main` hacen falta 2, y **entre ellas debe estar obligatoriamente la del profesor**. Nadie aprueba su propia PR.
- Para mergear: CI en verde y sin conflictos.
- Merge a `develop`: **Squash and merge**. Merge a `main`: **Merge commit**. Nunca squash ni rebase en la promoción a `main`.
