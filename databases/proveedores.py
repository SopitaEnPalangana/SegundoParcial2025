import sqlite3

def crear_tabla_proveedores():
        conn = sqlite3.connect("gestion.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS proveedores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                localidad TEXT NOT NULL,
                condicion DOUBLE NOT NULL
            )""")
        conn.commit()
        conn.close()

def guardar_proveedor(nombre, localidad, condicion):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO proveedores (nombre, localidad, condicion) VALUES (?, ?, ?)",(nombre, localidad, condicion))
    conn.commit()
    conn.close()

def ver_proveedores():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, localidad, condicion FROM proveedores")
    datos = cursor.fetchall()
    conn.close()
    return datos

def actualizar_datos(id, nombre, localidad, condicion):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE proveedores
        SET nombre = ?, localidad = ?, condicion = ?
        WHERE id = ?
        """, (nombre, localidad, condicion, id))
    conn.commit()
    conn.close()

def eliminar_proveedor(id):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM proveedores WHERE id = ?",(id,))
    conn.commit()
    conn.close()