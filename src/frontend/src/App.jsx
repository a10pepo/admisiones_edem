import { useEffect, useState } from "react";

export default function App() {
  const [mensaje, setMensaje] = useState("Cargando…");

  useEffect(() => {
    fetch("/api/saludo")
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((datos) => setMensaje(datos.mensaje))
      .catch((error) => setMensaje(`No se pudo conectar con la API (${error.message})`));
  }, []);

  return (
    <main style={{ fontFamily: "system-ui, sans-serif", textAlign: "center", marginTop: "20vh" }}>
      <h1>Admisiones EDEM</h1>
      <p style={{ fontSize: "1.5rem" }}>{mensaje}</p>
      <small>React → FastAPI → PostgreSQL</small>
    </main>
  );
}
