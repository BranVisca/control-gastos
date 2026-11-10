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

cursor.execute(
    "INSERT INTO gastos (monto, categoria, descripcion) VALUES (?, ?, ?)",
    (150.0, "comida", "tacos"),
)
conexion.commit()

cursor.execute("SELECT * FROM gastos")
for fila in cursor.fetchall():
    print(fila)

conexion.close()