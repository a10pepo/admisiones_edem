# Frontend

Aplicación web del Proyecto de Admisiones de EDEM, desarrollada con **React** (con Vite).

Por ahora contiene la **demo de tecnologías** (hola mundo).

## Contenido

```
src/frontend/
├── src/App.jsx        # Página principal
├── src/main.jsx       # Punto de entrada de React
├── index.html
├── vite.config.js     # Redirige /api al backend
├── Dockerfile
└── package.json
```

## Arrancar en local

Desde la **raíz del repo**:

```bash
docker compose up --build
```

La web queda en http://localhost:5173. Las llamadas a `/api` se redirigen al backend, así que no hace falta configurar CORS.
