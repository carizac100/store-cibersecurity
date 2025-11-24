import psycopg2
from datetime import datetime

DB_CONFIG = {
    "host": "localhost",   # tu contenedor expone el puerto en localhost
    "port": 5433,          # el puerto que pusiste en docker-compose
    "user": "tienda_user",
    "password": "tienda_pass",
    "dbname": "tienda_db",
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

# -----------------------------
# ETAPA 1: RAW -> CORE (silver)
# -----------------------------
def cargar_clientes_core():
    """
    Lee clientes desde raw.clientes,
    limpia datos y los deja en core.clientes.
    """
    conn = get_connection()
    cur = conn.cursor()

    # Asegurar que la tabla core.clientes existe
    cur.execute("""
        CREATE TABLE IF NOT EXISTS core.clientes (
            id INTEGER PRIMARY KEY,
            nombre VARCHAR(100) NOT NULL,
            email VARCHAR(150) NOT NULL,
            telefono VARCHAR(30),
            acepto_politica BOOLEAN NOT NULL,
            origen VARCHAR(50) NOT NULL,
            fecha_registro TIMESTAMP NOT NULL
        );
    """)

    # Insertar / actualizar datos LIMPIOS desde RAW
    cur.execute("""
        INSERT INTO core.clientes (
            id, nombre, email, telefono, acepto_politica, origen, fecha_registro
        )
        SELECT
            id,
            TRIM(nombre) AS nombre_limpio,
            LOWER(email) AS email_limpio,
            telefono,
            acepto_politica,
            CASE
                WHEN origen ILIKE 'web%' THEN 'web'
                WHEN origen ILIKE 'tienda%' THEN 'tienda_fisica'
                ELSE 'otro'
            END AS origen_normalizado,
            fecha_registro
        FROM raw.clientes
        WHERE email IS NOT NULL
        ON CONFLICT (id) DO UPDATE SET
            nombre = EXCLUDED.nombre,
            email = EXCLUDED.email,
            telefono = EXCLUDED.telefono,
            acepto_politica = EXCLUDED.acepto_politica,
            origen = EXCLUDED.origen,
            fecha_registro = EXCLUDED.fecha_registro;
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("[ETL] RAW -> CORE (clientes) completado")

# -----------------------------
# ETAPA 2: CORE -> GOLD
# -----------------------------
def generar_resumen_clientes_gold():
    """
    Toma datos desde core.clientes
    y genera un resumen diario en gold.resumen_clientes.
    """
    conn = get_connection()
    cur = conn.cursor()

    # Crear tabla GOLD si no existe
    cur.execute("""
        CREATE TABLE IF NOT EXISTS gold.resumen_clientes (
            fecha DATE PRIMARY KEY,
            total_clientes INTEGER,
            total_web INTEGER,
            total_tienda INTEGER,
            total_otro_origen INTEGER
        );
    """)

    # Insertar / actualizar resumen del día
    cur.execute("""
        INSERT INTO gold.resumen_clientes (
            fecha, total_clientes, total_web, total_tienda, total_otro_origen
        )
        SELECT
            CURRENT_DATE,
            COUNT(*) AS total_clientes,
            COUNT(*) FILTER (WHERE origen = 'web') AS total_web,
            COUNT(*) FILTER (WHERE origen = 'tienda_fisica') AS total_tienda,
            COUNT(*) FILTER (WHERE origen NOT IN ('web', 'tienda_fisica')) AS total_otro_origen
        FROM core.clientes
        ON CONFLICT (fecha) DO UPDATE SET
            total_clientes = EXCLUDED.total_clientes,
            total_web = EXCLUDED.total_web,
            total_tienda = EXCLUDED.total_tienda,
            total_otro_origen = EXCLUDED.total_otro_origen;
    """)

    conn.commit()
    cur.close()
    conn.close()
    print("[ETL] CORE -> GOLD (resumen_clientes) completado")

# -----------------------------
# MAIN
# -----------------------------
def main():
    print(f"[{datetime.now()}] Iniciando ETL...")
    cargar_clientes_core()
    generar_resumen_clientes_gold()
    print(f"[{datetime.now()}] ETL finalizada correctamente")

if __name__ == "__main__":
    main()
