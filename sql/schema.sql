-- Tabla de clientes nuevos de la tienda
CREATE TABLE IF NOT EXISTS clientes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    telefono VARCHAR(30),
    acepto_politica BOOLEAN NOT NULL DEFAULT FALSE,
    origen VARCHAR(50) NOT NULL DEFAULT 'web',
    fecha_registro TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Tabla de descuentos asociados a cada cliente
CREATE TABLE IF NOT EXISTS descuentos (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes(id),
    codigo VARCHAR(50) NOT NULL UNIQUE,
    porcentaje NUMERIC(5,2) NOT NULL DEFAULT 10.0,
    fecha_creacion TIMESTAMP NOT NULL DEFAULT NOW(),
    fecha_expiracion TIMESTAMP NOT NULL,
    usado BOOLEAN NOT NULL DEFAULT FALSE,
    fecha_uso TIMESTAMP
);

-- "Blockchain" interna: cadena de huellas (hashes) de cada descuento creado
CREATE TABLE IF NOT EXISTS blockchain_log (
    id SERIAL PRIMARY KEY,
    cliente_id INTEGER NOT NULL REFERENCES clientes(id),
    codigo_descuento VARCHAR(50) NOT NULL,
    data_hash VARCHAR(64) NOT NULL,
    prev_hash VARCHAR(64),
    current_hash VARCHAR(64) NOT NULL,
    fecha_bloque TIMESTAMP NOT NULL DEFAULT NOW()
);
