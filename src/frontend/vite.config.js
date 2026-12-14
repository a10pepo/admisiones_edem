import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Las llamadas a /api se redirigen al back (en Docker: http://back:8000)
export default defineConfig({
  plugins: [react()],
  server: {
    host: "0.0.0.0",
    port: 5173,
    proxy: {
      "/api": process.env.API_URL || "http://localhost:8000",
    },
  },
});
