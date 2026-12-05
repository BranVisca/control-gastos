import sqlite3

ARCHIVO_DB = "gastos.db"


def conectar():
    return sqlite3.connect(ARCHIVO_DB)


def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS gastos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            monto REAL NOT NULL,
            categoria TEXT NOT NULL,
            descripcion TEXT
        )
    """)
    conexion.commit()
    conexion.close()


def agregar_gasto(monto, categoria, descripcion):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO gastos (monto, categoria, descripcion) VALUES (?, ?, ?)",
        (monto, categoria, descripcion),
    )
    conexion.commit()
    conexion.close()


def obtener_gastos():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT monto, categoria, descripcion FROM gastos ORDER BY id")
    filas = cursor.fetchall()
    conexion.close()
    return filas


def obtener_total():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT SUM(monto) FROM gastos")
    total = cursor.fetchone()[0]
    conexion.close()
    return total or 0


def total_por_categoria():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT categoria, SUM(monto) FROM gastos GROUP BY categoria")
    filas = cursor.fetchall()
    conexion.close()
    return filas


crear_tabla()

if __name__ == "__main__":
    print("=== Control de gastos ===")

    while True:
        while True:
            try:
                monto = float(input("¿Cuánto gastaste? "))
                break
            except ValueError:
                print("Eso no es un número, intenta de nuevo.")

        categoria = input("¿En qué categoría? (comida, transporte, etc.) ").strip()
        descripcion = input("Descripción: ").strip()

        agregar_gasto(monto, categoria, descripcion)

        otro = input("¿Registrar otro gasto? (s/n) ")
        if otro.lower() != "s":
            break

    print()
    print("=== Tus gastos ===")
    for monto, categoria, descripcion in obtener_gastos():
        print(f"- ${monto:.2f} | {categoria} | {descripcion}")

    print(f"Total gastado: ${obtener_total():.2f}")

    print()
    print("=== Total por categoría ===")
    for categoria, total in total_por_categoria():
        print(f"- {categoria}: ${total:.2f}")

        