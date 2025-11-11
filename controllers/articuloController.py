from databases import articulos as db
from models.articulo import Articulo

def crearTabla():
    db.crear_tabla_articulos()

def guardar(nombre, precio):
    db.guardar_articulo(nombre, precio)

def listar():
    listaArticulos = db.ver_articulos()
    return listaArticulos