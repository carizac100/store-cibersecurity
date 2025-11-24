from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import psycopg2
from datetime import datetime, timedelta
import hashlib

DB_CONFIG = {
    "host": "localhost",   # tu Postgres en Docker
    "port": 5433,
    "user": "tienda_user",
    "password": "tienda_pass",
    "dbname": "tienda_db",
}

app = FastAPI()

# Permitir que el front (React) hable con esta API
origins = [
    "http://localhost:3000",  # CRA por defecto
    "http://127.0.0.1:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ClienteCreate(BaseModel):
    nombre: str
    email: str
    telefono: str | None = None
    acepto_politica: bool
    origen: str = "web"

def calcular_hash(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()

@app.post("/clientes")
def crear_cliente(cliente: ClienteCreate):
    """
    Crea un cliente en RAW, genera un descuento
    y registra un bloque en raw.blockchain_log.
    """
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        # 1) Insertar cliente en RAW
        cur.execute(
            """
            INSERT INTO raw.clientes (nombre, email, telefono, acepto_politica, origen)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id;
            """,
            (
                cliente.nombre,
                cliente.email,
                cliente.telefono,
                cliente.acepto_politica,
                cliente.origen,
            ),
        )
        cliente_id = cur.fetchone()[0]

        # 2) Crear descuento asociado al cliente
        codigo = f"DISC-{cliente_id}"
        porcentaje = 10.0
        fecha_expiracion = datetime.utcnow() + timedelta(days=30)

        cur.execute(
            """
            INSERT INTO raw.descuentos (
                cliente_id, codigo, porcentaje, fecha_creacion, fecha_expiracion, usado
            )
            VALUES (%s, %s, %s, NOW(), %s, FALSE);
            """,
            (cliente_id, codigo, porcentaje, fecha_expiracion),
        )

        # 3) Registrar bloque en blockchain_log
        # 3.1 Obtener último hash (prev_hash)
        cur.execute(
            """
            SELECT current_hash
            FROM raw.blockchain_log
            ORDER BY id DESC
            LIMIT 1;
            """
        )
        row = cur.fetchone()
        prev_hash = row[0] if row else None

        # 3.2 Calcular data_hash con info sensible resumida
        base_str = f"{cliente_id}|{codigo}|{cliente.email}|{datetime.utcnow().isoformat()}"
        data_hash = calcular_hash(base_str)

        # 3.3 Calcular current_hash encadenando con prev_hash
        if prev_hash:
            current_hash = calcular_hash(f"{data_hash}|{prev_hash}")
        else:
            current_hash = data_hash

        # 3.4 Insertar el bloque
        cur.execute(
            """
            INSERT INTO raw.blockchain_log (
                cliente_id, codigo_descuento, data_hash, prev_hash, current_hash, fecha_bloque
            )
            VALUES (%s, %s, %s, %s, %s, NOW());
            """,
            (cliente_id, codigo, data_hash, prev_hash, current_hash),
        )

        # 4) Confirmar todo
        conn.commit()
        cur.close()
        conn.close()

        return {
            "id": cliente_id,
            "codigo_descuento": codigo,
            "message": "Cliente, descuento y bloque blockchain creados correctamente.",
        }

    except Exception as e:
        print("Error en crear_cliente:", e)
        raise HTTPException(status_code=500, detail="Error al guardar el cliente")
