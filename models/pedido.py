class Pedido:
    def __init__(self, dbID, repositor, proveedor, condicion, fecha, listaItems=None):
        self.dbID = dbID
        self.empleado = repositor
        self.proveedor = proveedor
        self.fecha = fecha
        self.descuento = condicion
        self.listaItems = listaItems if listaItems is not None else []

class Item:
    def __init__(self, articulo, cantidad, preciounitario):
        self.articulo = articulo
        self.cantidad = cantidad
        self.preciounitario = preciounitario
