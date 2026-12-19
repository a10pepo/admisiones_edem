# Guía de contribución

Proceso de trabajo con Git y GitHub en el Proyecto de Admisiones de EDEM: ramas, pull requests (PR), quién aprueba y condiciones de aprobación.

## 1. Ramas

**Ramas permanentes** (se crean una vez, nunca se borran, solo reciben cambios por PR):

| Rama | Propósito | Recibe PR desde |
|---|---|---|
| `develop` | Integración: todo entra primero aquí | Ramas de trabajo |
| `stage` | Pre-producción: se valida lo que va a salir | Solo `develop` |
| `main` | Producción: versión estable y entregable (rama por defecto) | Solo `stage` |

**Ramas de trabajo** (temporales): una por tarea, salen de `develop` y se borran al mergear.

```
feature/* ─┐
fix/*     ─┤
docs/*    ─┼──(squash)──► develop ──(merge commit)──► stage ──(merge commit)──► main
chore/*   ─┘
```

**Regla de oro:** todo cambio entra siempre por `develop`. Promocionar (`develop` → `stage` → `main`) no crea ni borra ramas.

## 2. Nombres de ramas de trabajo

Formato: `tipo/<nº-issue>-descripcion-corta`, en minúsculas y con guiones.

| Prefijo | Uso | Ejemplo |
|---|---|---|
| `feature/` | Nueva funcionalidad | `feature/12-login-google` |
| `fix/` | Arreglo de un bug | `fix/27-error-formulario` |
| `docs/` | Solo documentación | `docs/31-readme-instalacion` |
| `chore/` | Configuración (CI, repo, dependencias) | `chore/8-config-ci` |

No se usa `hotfix/`: un bug urgente es un `fix/` que recorre el flujo normal.

## 3. Requisitos para mergear

| | → `develop` | `develop` → `stage` | `stage` → `main` |
|---|:---:|:---:|:---:|
| Aprobaciones mínimas | 1 | 2 | 2 |
| De code owner (`.github/CODEOWNERS`) | ✅ | ✅ | ✅ |
| Del profesor | — | — | ✅ |
| CI en verde | ✅ | ✅ | ✅ |
| Sin conflictos | ✅ | ✅ | ✅ |
| Issue enlazada (`Closes #N`) | ✅ | — | — |
| Rama origen obligatoria | — | `develop` | `stage` |
| Tipo de merge | Squash and merge | Merge commit | Merge commit |

En todas: nadie aprueba su propia PR, y si se suben commits después de una aprobación, hay que volver a aprobar.

**Tipos de merge:** squash en `develop` deja un commit por tarea (historial limpio, fácil de revertir). Merge commit en `stage` y `main` mantiene las tres ramas sincronizadas. Nunca usar squash ni rebase en las promociones.

## 4. Ramas y issues

- Las ramas de trabajo se borran automáticamente al mergear (se pueden restaurar desde la PR).
- `develop`, `stage` y `main` están protegidas contra el borrado.
- Las issues se cierran automáticamente cuando el cambio llega a `main`. Para ello, la PR a `develop` lleva `Closes #N` **escrito en la descripción** (para varias: `Closes #3, closes #2`) y no se elimina del mensaje del commit al hacer squash.

## 5. Promoción a main

La promoción de ⁠ develop ⁠ a ⁠ main ⁠ es manual, mediante una pull request, y no se hace de forma automática al fusionar en ⁠ develop ⁠. ⁠ develop ⁠ es la rama de integración; ⁠ main ⁠ solo recibe las versiones que se decide promover, para mantener el control de qué cambios llegan.

•⁠  ⁠Cuándo: al final de cada sprint, o cuando una entrega esté lista.
•⁠  ⁠Cómo: se abre una PR de ⁠ develop ⁠ hacia ⁠ main ⁠ (sin issue enlazada) y se fusiona con Merge commit.
•⁠  ⁠Requisitos: 2 aprobaciones, una de ellas del profesor, CI en verde y sin conflictos.

## 6. Plantilla de PR

La plantilla está en `.github/pull_request_template.md` y aparece al abrir cualquier PR. En las promociones, «Issue relacionada» se deja vacía.

## Referencia

[GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
