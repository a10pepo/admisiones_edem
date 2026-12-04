# Continuous Integration (CI)

El CI está definido en [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) y se ejecuta con GitHub Actions.

## Cuándo se ejecuta

| Evento | Cuándo |
|---|---|
| `push` | En cada commit subido a cualquier rama. Al mergear una PR se produce un push en la rama destino, así que el CI también se ejecuta tras cada merge. |
| `pull_request` | Al abrir o actualizar una PR hacia `develop`, `stage` o `main`. |

Por eso en una PR aparecen los checks dos veces: una ejecución por el push a la rama y otra por la PR. Si llega un commit nuevo, las ejecuciones anteriores de la misma rama o PR se cancelan.

## Jobs

Todos los jobs son independientes: un fallo en uno no impide que se ejecuten los demás.

| Job | Qué comprueba | Estado (Sprint 1) |
|---|---|---|
| `actionlint` | Que el propio workflow es válido (sintaxis, expresiones y scripts de shell). | Activo |
| `format` | Que el código tiene el formato correcto. | Vacío |
| `security` | Vulnerabilidades en dependencias y código, y secretos expuestos. | Vacío |
| `tests` | Que los tests pasan. | Vacío |
| `integration` | Que los servicios arrancan juntos con Docker Compose y responden. | Vacío |

Los jobs vacíos solo muestran un mensaje y terminan en verde. Se irán completando en los siguientes sprints.

## Cómo completar los jobs

1. Esperar a que la tecnología de cada departamento esté decidida (issue #7) y exista su carpeta de código (issue #3).
2. En el job correspondiente de `ci.yml`, sustituir el paso con `echo` por un paso por departamento (Frontend, Backend, Data). Cada job incluye comentarios con lo que se espera.
3. Cada comprobación debe terminar con un código de salida distinto de 0 cuando falla. Las herramientas de formato deben usarse en modo comprobación, sin reescribir ficheros.
4. Si una herramienta necesita configurarse (versión de lenguaje, caché de dependencias), usar la acción oficial correspondiente y fijarla por SHA (ver abajo).
5. El job `integration` se completa cuando exista `docker-compose.yml`: levantar los servicios con `docker compose up -d --build --wait`, ejecutar los tests de integración y apagar con `docker compose down -v` en un paso con `if: always()`.

## Normas del workflow

- **Permisos mínimos:** el workflow solo tiene `contents: read`. Si un job necesita más, se declaran en ese job, nunca a nivel global.
- **Acciones fijadas por SHA:** cada `uses:` apunta al SHA completo del commit, con la versión en un comentario (`# v7.0.1`). Para actualizar una acción, se cambian el SHA y el comentario en una PR.
- **Checkout sin credenciales:** `persist-credentials: false` evita que el token de GitHub quede guardado en el repositorio clonado.
- **Herramientas descargadas:** se fijan por versión y se verifica su checksum SHA-256 (ver el job `actionlint`).
- **Secretos:** el CI actual no necesita ninguno. Si en el futuro hace falta, se añaden en *Settings → Secrets and variables → Actions* y se documentan aquí; nunca se escriben en el workflow.

## Validar el workflow en local

```bash
actionlint .github/workflows/ci.yml
```

Instalación: <https://github.com/rhysd/actionlint/blob/main/docs/install.md>
