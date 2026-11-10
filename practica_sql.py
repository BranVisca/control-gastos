import sqlite3

conexion = sqlite3.connect("gastos.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS gastos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        monto REAL NOT NULL,
        categoria TEXT NOT NULL,
        descripcion TEXT
    )
""")

#cursor.execute(
#     "INSERT INTO gastos (monto, categoria, descripcion) VALUES (?, ?, ?)",
#     (80.0, "transporte", "camión"),
# )
# cursor.execute(
#     "INSERT INTO gastos (monto, categoria, descripcion) VALUES (?, ?, ?)",
#     (1200.0, "renta", "mes de noviembre"),
# )
# conexion.commit()

cursor.execute("SELECT categoria, SUM(monto) FROM gastos GROUP BY categoria")
for fila in cursor.fetchall():
    print(fila) 


conexion.close()
