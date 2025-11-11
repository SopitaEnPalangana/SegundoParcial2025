import sqlite3

def crear_tabla_pedidos():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pedidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            repositor_id INTEGER NOT NULL,
            proveedor_id INTEGER NOT NULL,
            fecha TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (repositor_id) REFERENCES repositores(id),
            FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
        )""")
    conn.commit()
    conn.close()

def guardar_pedido(repositorID, proveedorID):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute("INSERT INTO pedidos (repositor_id, proveedor_id) VALUES (?, ?)",(repositorID, proveedorID))
    pedido_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return pedido_id

def listar_pedidos():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute("""SELECT 
                   pedido.id, 
                   repo.nombre AS repositor, 
                   prov.nombre AS proveedor, 
                   pedido.fecha 
                   FROM pedidos pedido
                   JOIN repositores repo ON pedido.repositor_id = repo.id
                   JOIN proveedores prov ON pedido.proveedor_id = prov.id
                   """)
    datos = cursor.fetchall()
    conn.close()
    return datos

def crear_tabla_items():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            articulo_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL,
            preciounitario DOUBLE NOT NULL,
            pedido_id INTEGER NOT NULL,
            FOREIGN KEY (articulo_id) REFERENCES articulos(id),
            FOREIGN KEY (pedido_id) REFERENCES pedidos(id)
        )""")
    conn.commit()
    conn.close()

def guardar_item(articuloID, cantidad, precio, pedidoID):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    cursor.execute("INSERT INTO items (articulo_id, cantidad, preciounitario, pedido_id) VALUES (?, ?, ?, ?)",(articuloID, cantidad, precio, pedidoID))
    conn.commit()
    conn.close()

def datos_pedido_completo(pedidoID):
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")   
    cursor.execute("""SELECT
                   pedido.id,
                   repo.nombre AS repositor, 
                   prov.nombre AS proveedor, 
                   prov.condicion,
                   pedido.fecha,
                   art.nombre AS articulo,
                   item.cantidad,
                   item.preciounitario
                   FROM pedidos pedido
                   JOIN repositores repo ON pedido.repositor_id = repo.id
                   JOIN proveedores prov ON pedido.proveedor_id = prov.id
                   JOIN items item ON item.pedido_id = pedido.id
                   JOIN articulos art ON item.articulo_id = art.id
                   WHERE pedido.id = ?""", (pedidoID,))
    datos = cursor.fetchall()
    conn.close()
    return datos

def borrartablas():
    conn = sqlite3.connect("gestion.db")
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS items;")
    cursor.execute("DROP TABLE IF EXISTS pedidos;")
    cursor.execute("DROP TABLE IF EXISTS repositores;")
    cursor.execute("DROP TABLE IF EXISTS empleados;")
    cursor.execute("DROP TABLE IF EXISTS articulos;")
    conn.commit()
    conn.close()