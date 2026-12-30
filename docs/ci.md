# Continuous Integration (CI)

El CI está definido en [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) y se ejecuta con GitHub Actions.

## Cuándo se ejecuta

| Evento | Cuándo |
|---|---|
| `push` | En cada commit subido a cualquier rama. Al mergear una PR se produce un push en la rama destino, así que el CI también se ejecuta tras cada merge. |
| `pull_request` | Al abrir o actualizar una PR hacia `develop`, `stage` o `main`. |

Por eso en una PR aparecen los checks dos veces: una ejecución por el push a la rama y otra por la PR. El job `report` solo se ejecuta en la de la PR; en la del push aparece como omitido (*skipped*), y es lo esperado. Si llega un commit nuevo, las ejecuciones anteriores de la misma rama o PR se cancelan.

## Jobs

Los jobs de comprobación son independientes: un fallo en uno no impide que se ejecuten los demás. El job `report` espera a que terminen todos para publicar el resultado.

| Job | Qué comprueba | Estado (Sprint 1) |
|---|---|---|
| `actionlint` | Que el propio workflow es válido (sintaxis, expresiones y scripts de shell). | Activo |
| `format` | Que el código tiene el formato correcto. | Vacío |
| `security` | Vulnerabilidades en dependencias y código, y secretos expuestos. | Vacío |
| `tests` | Que los tests pasan. | Activo (Backend) |
| `integration` | Que los servicios arrancan juntos con Docker Compose y responden. | Vacío |
| `report` | No comprueba nada: publica en la PR un comentario con el resultado de los demás jobs. | Activo |

Los jobs vacíos solo muestran un mensaje y terminan en verde. Un check en verde de un job vacío indica que se ha ejecutado, no que haya comprobado nada: la columna `Implementación` del informe en la PR muestra qué jobs realizan ya comprobaciones reales. Se irán completando en los siguientes sprints.

## Cómo completar los jobs

1. Esperar a que la tecnología de cada departamento esté decidida (issue #7) y exista su carpeta de código (issue #3).
2. En el job correspondiente de `ci.yml`, sustituir el paso con `echo` por un paso por departamento (Frontend, Backend, Data). Cada job incluye comentarios con lo que se espera.
3. Cada comprobación debe terminar con un código de salida distinto de 0 cuando falla. Las herramientas de formato deben usarse en modo comprobación, sin reescribir ficheros.
4. Si una herramienta necesita configurarse (versión de lenguaje, caché de dependencias), usar la acción oficial correspondiente y fijarla por SHA (ver abajo).
5. El job `integration` se completa cuando exista `docker-compose.yml`: levantar los servicios con `docker compose up -d --build --wait`, ejecutar los tests de integración y apagar con `docker compose down -v` en un paso con `if: always()`.
6. Al convertir un job vacío en real, cambiar su estado de `Pendiente` a `Activo` en el objeto `implementation` del job `report` (ver abajo).

## Job `tests`

Ejecuta los tests de pytest del backend (`src/backend/tests/`) contra un PostgreSQL real:

- Levanta un servicio `postgres:16-alpine` (la misma versión que `docker-compose.yml`) con una base de datos `admisiones_test`. El job espera a que el servicio esté listo gracias a su *healthcheck*.
- Instala Python 3.12 con `actions/setup-python`, con caché de pip según `src/backend/requirements.txt`.
- Instala las dependencias y ejecuta `python -m pytest` desde `src/backend`.
- Los tests aplican `db/init.sql` al empezar y vacían las tablas antes de cada test. Por eso `TEST_DATABASE_URL` debe apuntar a una base de datos cuyo nombre termine en `_test`: si no, los tests se niegan a arrancar.

Las credenciales de PostgreSQL del job solo existen dentro de la ejecución y no son secretos. Cómo ejecutar los tests en local: [`src/backend/README.md`](../src/backend/README.md#tests).

Frontend y Data añadirán sus pasos a este mismo job cuando tengan tests.

## Informe en la PR

El job `report` publica un comentario en la PR con el resultado del CI, para verlo sin entrar en la pestaña *Checks*.

**Cuándo se ejecuta:**

- Solo en Pull Requests procedentes de ramas de este propio repositorio. La condición que lo garantiza se mantiene en el código por seguridad; no conviene eliminarla.
- Se ejecuta aunque algún job falle (`!cancelled()`), para que el informe muestre el fallo. No se ejecuta si la ejecución se cancela, por ejemplo al llegar un commit nuevo.

**Qué publica:** una tabla con cada job, su resultado (`Ejecución`) y si ya realiza comprobaciones reales (`Implementación`), junto con el commit evaluado y un enlace a la ejecución completa.

**Sin duplicados:** el comentario incluye una marca oculta (`<!-- ci-report -->`). En cada ejecución, el job busca un comentario de `github-actions[bot]` con esa marca: si existe lo actualiza, y si no, crea uno nuevo. Así cada PR tiene un único informe, que refleja el último commit.

**Autenticación:** usa el `GITHUB_TOKEN` que GitHub Actions genera automáticamente en cada ejecución, con el permiso `pull-requests: write` que declara el job. No hay que configurar ningún secreto.

**Mantenimiento:**

- Al implementar un job real, actualizar su estado en el objeto `implementation` del script.
- Al añadir un job nuevo, incluirlo en `needs` del job `report` y en `implementation`.
- Utiliza `actions/github-script`, fijado por SHA como el resto de acciones.

## Plantilla de Pull Request

La plantilla está en [`.github/pull_request_template.md`](../.github/pull_request_template.md). GitHub solo usa las plantillas que están en la rama por defecto del repositorio (`main`), así que aparecerá automáticamente en las PR nuevas cuando este archivo llegue a `main` tras las promociones `develop` → `stage` → `main`. No se aplica a las PR ya abiertas. Incluye:

- **Issue relacionada:** `Closes #N`, necesario para que la issue se cierre al llegar a `main`. En las promociones `develop` → `stage` y `stage` → `main` se deja vacía.
- **Qué cambia** y **Tipo de cambio**, según el prefijo de la rama.
- **Cómo se ha probado:** pasos para comprobar los cambios.
- **Checklist** antes de pedir revisión: rama, destino, pruebas, formato, CI en verde, documentación y ausencia de datos personales o credenciales.
- Un apartado opcional sobre cómo nos hemos sentido haciendo la tarea.

## Normas del workflow

- **Permisos mínimos:** el workflow tiene `contents: read` a nivel global. Si un job necesita más, se declaran en ese job, nunca a nivel global. Por ejemplo, `report` declara `pull-requests: write` para comentar en la PR. Los permisos de un job sustituyen a los globales para ese job.
- **Acciones fijadas por SHA:** cada `uses:` apunta al SHA completo del commit, con la versión en un comentario (`# v7.0.1`). Para actualizar una acción, se cambian el SHA y el comentario en una PR.
- **Checkout sin credenciales:** `persist-credentials: false` evita que el token de GitHub quede guardado en el repositorio clonado.
- **Herramientas descargadas:** se fijan por versión y se verifica su checksum SHA-256 (ver el job `actionlint`).
- **Secretos:** el CI actual no necesita ninguno. Si en el futuro hace falta, se añaden en *Settings → Secrets and variables → Actions* y se documentan aquí; nunca se escriben en el workflow.

## Validar el workflow en local

```bash
actionlint .github/workflows/ci.yml
```

Instalación: <https://github.com/rhysd/actionlint/blob/main/docs/install.md>
