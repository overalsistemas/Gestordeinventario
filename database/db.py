import sqlite3

DB_NAME = "inventario.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS inventario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        equipo TEXT NOT NULL,
        responsable TEXT NOT NULL,
        area TEXT NOT NULL,
        descripcion TEXT,
        etiqueta TEXT UNIQUE NOT NULL,
        condicion TEXT NOT NULL,
        validacion TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()