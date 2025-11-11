import tkinter as tk
from tkinter import ttk, messagebox
from tabs import articulos
from tabs import empleados
from tabs import pedidos
from tabs import proveedores

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestion de Pedidos")
        self.geometry("700x800")

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True)

        self.tabs = {}
        self.addTab("Pedidos", pedidos.PedidosTab)
        self.addTab("Proveedores", proveedores.ProveedoresTab)
        self.addTab("Articulos", articulos.ArticulosTab)
        self.addTab("Empleados", empleados.EmpleadosTab)

    def addTab(self, nombre, ClaseTab):
        frame = ClaseTab(self.notebook, controller=self)
        self.notebook.add(frame, text=nombre)
        self.tabs[nombre] = frame

    def selectTab(self, nombre):
        index = list(self.tabs.keys()).index(nombre)
        self.notebook.select(index)

if __name__ == "__main__":
    app = App()
    app.mainloop()