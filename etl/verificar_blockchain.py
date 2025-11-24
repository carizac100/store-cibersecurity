import psycopg2
import hashlib
import sys

DB_CONFIG = {
    "host": "localhost",
    "port": 5433,
    "user": "tienda_user",
    "password": "tienda_pass",
    "dbname": "tienda_db",
}

def sha256(texto: str) -> str:
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()

def verificar_cadena() -> int:
    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    cur.execute("""
        SELECT id, cliente_id, codigo_descuento, data_hash, prev_hash, current_hash
        FROM raw.blockchain_log
        ORDER BY id;
    """)

    filas = cur.fetchall()
    cur.close()
    conn.close()

    if not filas:
        print("⚠ No hay bloques en blockchain_log.")
        return 0

    anterior_current = None
    todo_ok = True

    for (id_bloque, cliente_id, codigo, data_hash, prev_hash, current_hash) in filas:
        print(f"\n🔗 Verificando bloque {id_bloque} (cliente {cliente_id}, código {codigo})")

        # 1) prev_hash debe coincidir con el current_hash del bloque anterior
        if id_bloque == 1:
            if prev_hash is not None:
                print("❌ ERROR: el primer bloque debería tener prev_hash = NULL")
                todo_ok = False
        else:
            if prev_hash != anterior_current:
                print("❌ ALERTA: prev_hash NO coincide con el current_hash del bloque anterior")
                todo_ok = False

        # 2) current_hash debe ser hash(data_hash | prev_hash) o = data_hash si es el primero
        if prev_hash is None:
            esperado = data_hash
        else:
            esperado = sha256(f"{data_hash}|{prev_hash}")

        if current_hash != esperado:
            print("❌ ALERTA: current_hash NO coincide con el hash calculado")
            todo_ok = False
        else:
            print("✅ Bloque válido")

        anterior_current = current_hash

    if todo_ok:
        print("\n✅ Cadena de bloques íntegra (no se detectan manipulaciones).")
        return 0
    else:
        print("\n🚨 ALERTA: Se detectaron inconsistencias en la cadena de bloques.")
        return 1

if __name__ == "__main__":
    codigo_salida = verificar_cadena()
    sys.exit(codigo_salida)
