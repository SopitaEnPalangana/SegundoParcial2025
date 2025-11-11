from databases import pedidos as db
from models.pedido import Pedido, Item

def crearTablas():
    db.crear_tabla_pedidos()
    db.crear_tabla_items()

def listar():
    listaPedidos = db.listar_pedidos()
    return listaPedidos

def detallarPedido(pedidoID):
    datos = db.datos_pedido_completo(pedidoID)

    if not datos:
        print("Pedido Vacio")
    else:    
        pedido_id, repositor, proveedor, condicion, fecha, _, _, _ = datos[0]
        lista_items = []
        for fila in datos:
            _, _, _, _, _, articulo, cantidad, preciounitario = fila
            item = Item(articulo, cantidad, preciounitario)
            lista_items.append(item)
        PedidoDetallado = Pedido(pedido_id, repositor, proveedor, condicion, fecha, lista_items)
        return PedidoDetallado

def nuevo(repositorID, proveedorID):
    return db.guardar_pedido(repositorID, proveedorID)  #me retorna el id del pedido nuevo

def agregarItem(articuloID, cantidad, precio, pedidoID):
    db.guardar_item(articuloID, cantidad, precio, pedidoID)

def borrar():
    db.borrartablas()