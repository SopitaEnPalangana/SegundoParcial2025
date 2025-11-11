import tkinter as tk
from tkinter import ttk, messagebox
from controllers import proveedorController as Proveedores
from controllers import articuloController as Articulos
from controllers import pedidoController as Pedidos

class PedidosTab(ttk.Frame):
    def __init__(self, parent, controller): #idk what the parent is
        super().__init__(parent)

        ttk.Label(self, text="Pedidos").pack(pady=10)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(pady=5)

        ttk.Button(botones_frame, text="Mostrar Pedidos", command=self.mostrar_pedidos).grid(row=0, column=0, columnspan=5, pady=10)
        ttk.Button(botones_frame, text="Nuevo Pedido", command=self.agregar_pedido).grid(row=0, column=7, columnspan=5, pady=10)
        self.BotonDetalles = ttk.Button(botones_frame, text="Ver Detalles", command=self.detalle_pedido, state="disabled")
        self.BotonDetalles.grid(row=0, column=13, columnspan=5, pady=10)
        
        self.contenido_frame = ttk.Frame(self)
        self.contenido_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.detalle_frame = ttk.Frame(self)
        self.detalle_frame.pack(fill="both", expand=True, padx=10, pady=10)

        Pedidos.crearTablas()

    def limpiar(self):
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()

    def agregar_pedido(self):
        self.limpiar()

        print("--------------------------------------")
        print("Intentando crear un nuevo pedido")
        print("--------------------------------------")

        ttk.Label(self.contenido_frame, text="Nuevo Pedido").pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Nuevo Pedido", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_form, text="Repositor (ingrese su codigo):").grid(row=0, column=0, padx=5, pady=5)
        self.entry_repositorID = tk.Entry(frm_form)
        self.entry_repositorID.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Proveedor:").grid(row=1, column=0, padx=5, pady=5)
        listaProveedores = Proveedores.listar()
        self.proveedores = [Proveedores.Proveedor(*fila) for fila in listaProveedores]
        self.combo_proveedor = ttk.Combobox(frm_form, values=[prov.nombre for prov in self.proveedores], state="readonly")
        self.combo_proveedor.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(frm_form, text="Crear Pedido", command=self.crear_pedido).grid(row=5, column=0, columnspan=2, pady=10)

    def crear_pedido(self):
        print("Creando nuevo pedido")

        repositorID = self.entry_repositorID.get()
        nombreProv = self.combo_proveedor.get()
        proveedor = next((prov for prov in self.proveedores if prov.nombre == nombreProv), None)
        proveedorID = proveedor.dbID

        try:
            self.pedidoID = Pedidos.nuevo(repositorID, proveedorID)
            self.crear_item()
            print("--------------------------------------")
            print("Pedido guardado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo crear el pedido: \n {exp}")
            print("--------------------------------------")
            print("No se pudo guardar el pedido: \n", exp)
            print("--------------------------------------")

    def crear_item(self):
        ttk.Label(self.contenido_frame, text="Nuevo Item").pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Nuevo Item", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        listaArticulos = Articulos.listar()
        self.articulos = [Articulos.Articulo(*fila) for fila in listaArticulos]
        tk.Label(frm_form, text="Articulo (id):").grid(row=2, column=0, padx=5, pady=5)
        self.combo_articulo = ttk.Combobox(frm_form, values=[art.nombre for art in self.articulos],state="readonly")
        self.combo_articulo.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Cantidad:").grid(row=2, column=7, padx=5, pady=5)
        self.entry_cantidad = tk.Entry(frm_form)
        self.entry_cantidad.grid(row=2, column=8, padx=5, pady=5)

        ttk.Button(frm_form, text="Registrar en pedido", command=self.agregar_item).grid(row=5, column=0, columnspan=2, pady=10)
        ttk.Button(frm_form, text="Agregar otro Articulo", command=self.crear_item).grid(row=5, column=4, columnspan=2, pady=10)


    def agregar_item(self):
        print("agregando item al pedido")

        nombreArt = self.combo_articulo.get()
        articulo = next((art for art in self.articulos if art.nombre == nombreArt), None)
        cantidad = self.entry_cantidad.get()

        try:
            Pedidos.agregarItem(articulo.dbID, cantidad, articulo.precio, self.pedidoID)

            messagebox.showinfo("info" ,"Item agregado correctamente ")  
            print("--------------------------------------")
            print("Item agregado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo agregar el item: \n {exp}")
            print("--------------------------------------")
            print("No se pudo agregar el item: \n", exp)
            print("--------------------------------------")

    def mostrar_pedidos(self):
        self.limpiar()

        self.tree = ttk.Treeview(self.contenido_frame, columns=("pedidonro", "repositor", "proveedor", "fecha"), show="headings", height=10)
        self.tree.heading("pedidonro", text="Pedido Nro")
        self.tree.column("pedidonro", width=8, anchor="center")
        self.tree.heading("repositor", text="Empleado")
        self.tree.column("repositor", width=100, anchor="center")
        self.tree.heading("proveedor", text="Proveedor")
        self.tree.column("proveedor", width=100, anchor="center")
        self.tree.heading("fecha", text="Fecha")
        self.tree.column("fecha", width=100, anchor="center")
        self.tree.pack(fill="both", padx=10, pady=(10, 10), expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_pedido)

        try:
            listaPedidos = Pedidos.listar()
            for pedido in listaPedidos:
                self.tree.insert("", "end", values=pedido)
            print("--------------------------------------")
            print("Pedidos mostrados con éxito")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo mostrar los pedidos: \n {exp}")
            print("--------------------------------------")
            print("Falló la muestra de pedidos: \n", exp)
            print("--------------------------------------")

    def seleccionar_pedido(self, event):
        seleccion = self.tree.selection()

        item = self.tree.item(seleccion)
        valores = item["values"]
        self.PedidoDetallado = Pedidos.detallarPedido(valores[0])

        if self.PedidoDetallado:
            self.BotonDetalles.config(state="normal")

    def detalle_pedido(self):
        for widget in self.detalle_frame.winfo_children():
            widget.destroy()

        p = self.PedidoDetallado
        texto_pedido = tk.Text(self.detalle_frame, width=60)
        texto_pedido.pack(padx=10, pady=10)

        texto = (
            "Detalle del Pedido\n"
            "-----------------------------------------\n"
            f"Pedido Nº: {p.dbID}\n"
            f"Realizado por: {p.empleado}\n"
            f"Proveedor: {p.proveedor}\n"
            f"Fecha: {p.fecha}\n"
            "-----------------------------------------\n"
            f"{'Cantidad':<10}{'Artículo':<20}{'Precio':<10}{'Subtotal':<10}\n"
        )
        SumaPedido = 0
        for item in p.listaItems:
            subtotal = item.cantidad * item.preciounitario
            SumaPedido += subtotal
            texto += f"{item.cantidad:<10}{item.articulo:<20}${item.preciounitario:<10}${subtotal:<10}\n"

        texto += ("\n \n \n"
                  f"{'          Subtotal Pedido: ':<40}${SumaPedido}\n"
                  f"{'          Descuento Proveedor:':<40}{p.descuento}%\n"
                  "\n \n")
        
        montoDescuento = SumaPedido * (p.descuento / 100)
        total = SumaPedido - montoDescuento

        texto += (f"{'Total: ':<40}${total}\n"
                "-----------------------------------------\n")

        texto_pedido.insert("1.0", texto)
        texto_pedido.config(state="disabled")


