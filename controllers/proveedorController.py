from databases import proveedores as db
from models.proveedor import Proveedor

def crearTabla():
    db.crear_tabla_proveedores()

def guardar(nombre, localidad, condicion):
    db.guardar_proveedor(nombre, localidad, condicion)

def listar(): 
    listaProveedores = db.ver_proveedores()
    return listaProveedores

def actualizar(id, nombre, localidad, condicion):
    db.actualizar_datos(id, nombre, localidad, condicion)

def eliminar(id):
    db.eliminar_proveedor(id)