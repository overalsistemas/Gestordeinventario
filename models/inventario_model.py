from database.db import conectar


def insertar(equipo, responsable, area, descripcion, etiqueta, condicion, validacion):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO inventario 
    (equipo, responsable, area, descripcion, etiqueta, condicion, validacion)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (equipo, responsable, area, descripcion, etiqueta, condicion, validacion))

    conn.commit()
    conn.close()


def obtener_todos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, equipo, responsable, area, descripcion, etiqueta, condicion, validacion
    FROM inventario
    """)

    data = cursor.fetchall()
    conn.close()
    return data


def eliminar(etiqueta):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM inventario WHERE etiqueta = ?", (etiqueta,))

    conn.commit()
    conn.close()