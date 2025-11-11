import sqlite3

def crear_tabla_repositores():
        conn = sqlite3.connect("gestion.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS repositores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL
            )""")
        conn.commit()
        conn.close()

def guardar_repositor(nombre):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO repositores (nombre) VALUES (?)",(nombre,))
    conn.commit()
    conn.close()

def ver_repositores():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre FROM repositores")
    datos = cursor.fetchall()
    conn.close()
    return datos