-- Se ejecuta solo la primera vez que se crea la base de datos
CREATE TABLE saludos (
    id      SERIAL PRIMARY KEY,
    mensaje TEXT NOT NULL
);

INSERT INTO saludos (mensaje) VALUES ('¡Hola mundo desde PostgreSQL!');
