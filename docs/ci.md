# Continuous Integration (CI)

El sistema de integración continua (CI) del proyecto comprueba automáticamente los cambios que se suben al repositorio, para detectar errores antes de integrarlos y facilitar el trabajo conjunto entre los distintos equipos.

Está definido en [`.github/workflows/ci.yml`](../.github/workflows/ci.yml), se ejecuta con GitHub Actions y usa las tecnologías del proyecto para comprobar el formato del código, la seguridad de las dependencias, los tests y la integración de los servicios.

## Cuándo se ejecuta

| Evento | Cuándo |
|---|---|
| `push` | En cada push a cualquier rama. Al mergear una PR se produce un push en la rama destino, así que el CI también se ejecuta tras cada merge. |
| `pull_request` | Al abrir o actualizar una PR hacia `develop`, `stage` o `main`. |

Una rama con una PR abierta hacia una rama permanente genera dos ejecuciones por cada push: una por el `push` a la rama y otra por la PR. El job `report` solo se ejecuta en la de la PR; en la del `push` aparece como omitido (*skipped*), y es lo esperado. Una rama sin PR genera solo la ejecución del `push`. Si llega un push nuevo, las ejecuciones anteriores de la misma rama o PR se cancelan.

## Jobs

Los jobs de comprobación son independientes: un fallo en uno no impide que se ejecuten los demás. El job `report` espera a que terminen todos para publicar el resultado.

| Job | Qué comprueba | Herramienta | Estado |
|---|---|---|---|
| `actionlint` | Que el propio workflow es válido (sintaxis, expresiones y scripts de shell). | actionlint | Activo |
| `format` | Que el backend (`src/backend`) cumple el formato y las reglas de código. | Ruff | Activo (solo backend) |
| `security` | Que las dependencias del backend no tienen vulnerabilidades conocidas. | pip-audit | Activo (solo backend) |
| `tests` | Que los tests pasan. | pytest | Pendiente |
| `integration` | Que los servicios arrancan juntos y funcionan: API, base de datos, web y comunicación entre la web y la API. | Docker Compose y curl | Activo |
| `report` | Publica en la PR un comentario con el resultado de los demás jobs. | GitHub Actions | Activo |

Actualmente, las comprobaciones de formato y seguridad se aplican al backend, mientras que las de integración verifican el arranque y la comunicación entre los servicios de la aplicación. Las comprobaciones se irán ampliando conforme avance el desarrollo del proyecto.

Los jobs pendientes muestran un aviso durante su ejecución. La columna `Implementación` del informe permite distinguir las comprobaciones activas de las pendientes, independientemente de su resultado de ejecución.

### `format`

Ejecuta Ruff, con Python 3.12, sobre `src/backend`. Solo comprueba, nunca reescribe ficheros:

- `ruff format --check src/backend`: el código tiene el formato esperado.
- `ruff check src/backend`: el código cumple las reglas de Ruff. Se ejecuta aunque falle la comprobación anterior, para ver todos los problemas de una vez.

### `security`

Ejecuta `pip-audit --strict -r src/backend/requirements.txt`, con Python 3.12. Falla si alguna dependencia del backend tiene una vulnerabilidad conocida y, por `--strict`, también si alguna no se puede auditar. No modifica las dependencias.

`pip-audit` busca vulnerabilidades *conocidas* en las dependencias de `requirements.txt`. No analiza el código de la aplicación ni comprueba toda su seguridad.

### `tests`

Actualmente no existen tests en el proyecto, por lo que la ejecución de pytest queda pendiente. El job muestra un aviso y el informe de la PR refleja su estado.

### `integration`

Levanta el proyecto con Docker Compose y comprueba cuatro cosas:

1. `GET /api/health` responde `{"estado": "ok"}` (la API está levantada).
2. `GET /api/saludo` devuelve el saludo guardado en PostgreSQL: `¡Hola mundo desde PostgreSQL!`.
3. La web se sirve en el puerto 5173.
4. La web se comunica con la API a través del proxy de Vite: `GET http://localhost:5173/api/saludo` devuelve el mismo saludo.

Si algo falla, el job muestra el estado y los logs de los servicios. Al terminar, tanto si todo va bien como si no, apaga los contenedores y borra los volúmenes. Estas comprobaciones validan el funcionamiento básico de la aplicación y la comunicación entre sus servicios, pero no sustituyen a los tests funcionales.

## Informe en la PR

El job `report` publica automáticamente un comentario en la PR con los resultados del CI, incluso cuando alguna comprobación falla.

El informe muestra el resultado y el estado de implementación de cada job, junto con el commit evaluado y un enlace a la ejecución completa.

El mensaje general distingue tres casos:

- `❌ CI con comprobaciones no superadas`: identifica los jobs que han fallado o no se han ejecutado.
- `✅ Comprobaciones activas superadas · ⏳ Pendientes de implementar`: se han superado las comprobaciones activas, pero todavía existen jobs pendientes.
- `✅ Todas las comprobaciones superadas`: todos los jobs están implementados y han finalizado correctamente.
