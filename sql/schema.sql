-- Crear schemas
CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS gold;

-- Tablas RAW

CREATE TABLE IF NOT EXISTS raw.clientes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    telefono VARCHAR(30),
    acepto_politica BOOLEAN NOT NULL DEFAULT FALSE,
    origen VARCHAR(50) NOT NULL DEFAULT 'web',
    fecha_registro TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS raw.descuentos (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL,
    codigo VARCHAR(50) NOT NULL,
    porcentaje NUMERIC(5,2) NOT NULL DEFAULT 10.0,
    fecha_creacion TIMESTAMP NOT NULL DEFAULT NOW(),
    fecha_expiracion TIMESTAMP NOT NULL,
    usado BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_uso TIMESTAMP
);

CREATE TABLE IF NOT EXISTS raw.blockchain_log (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL,
    codigo_descuento VARCHAR(50) NOT NULL,
    data_hash VARCHAR(64) NOT NULL,
    prev_hash VARCHAR(64),
    current_hash VARCHAR(64) NOT NULL,
    fecha_bloque TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Llaves foráneas en RAW

ALTER TABLE raw.descuentos
ADD CONSTRAINT fk_descuentos_cliente
FOREIGN KEY (cliente_id) REFERENCES raw.clientes(id);

ALTER TABLE raw.blockchain_log
ADD CONSTRAINT fk_blockchain_cliente
FOREIGN KEY (cliente_id) REFERENCES raw.clientes(id);

