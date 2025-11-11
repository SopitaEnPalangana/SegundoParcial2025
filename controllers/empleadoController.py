from databases import repositores
    
def crearTabla():
    repositores.crear_tabla_repositores()

def guardar(nombre):
    repositores.guardar_repositor(nombre)

def listar():
    listaRepositores = repositores.ver_repositores()
    return listaRepositores