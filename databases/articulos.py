import sqlite3

def crear_tabla_articulos():
        conn = sqlite3.connect("gestion.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS articulos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio DOUBLE NOT NULL
            )""")
        conn.commit()
        conn.close()

def guardar_articulo(nombre, precio):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO articulos (nombre, precio) VALUES (?, ?)",(nombre, precio))
    conn.commit()
    conn.close()

def ver_articulos():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, precio FROM articulos")
    datos = cursor.fetchall()
    conn.close()
    return datos