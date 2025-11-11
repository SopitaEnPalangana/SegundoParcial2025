import tkinter as tk
from tkinter import ttk, messagebox
from controllers import articuloController as Articulo

class ArticulosTab(ttk.Frame):
    def __init__(self, parent, controller): #idk what the parent is
        super().__init__(parent)

        ttk.Label(self, text="Articulos").pack(pady=10)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(pady=5)
        ttk.Button(botones_frame, text="Mostrar Articulos", command=self.mostrar_articulos).grid(row=0, column=0, columnspan=5, pady=10)
        ttk.Button(botones_frame, text="Agregar Articulo", command=self.agregar_articulo).grid(row=0, column=7, columnspan=5, pady=10)
        
        self.contenido_frame = ttk.Frame(self)
        self.contenido_frame.pack(fill="both", expand=True, padx=10, pady=10)

        Articulo.crearTabla()

    def limpiar(self):
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()

    def mostrar_articulos(self):
        self.limpiar()

        self.tree = ttk.Treeview(self.contenido_frame, columns=("codigo", "nombre", "precio"), show="headings", height=10)
        self.tree.heading("codigo", text="Código")
        self.tree.column("codigo", width=8, anchor="center")
        self.tree.heading("nombre", text="Articulo")
        self.tree.column("nombre", width=100, anchor="center")
        self.tree.heading("precio", text="Precio")
        self.tree.column("precio", width=100, anchor="center")
        self.tree.pack(fill="both", padx=10, pady=(10, 10), expand=True)

        try:
            listaArticulos = Articulo.listar()
            for articulo in listaArticulos:
                self.tree.insert("", "end", values=articulo)
            print("--------------------------------------")
            print("Articulos mostrados con éxito")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo mostrar los articulos: \n {exp}")
            print("--------------------------------------")
            print("Falló la muestra de articulos: \n", exp)
            print("--------------------------------------")

    def agregar_articulo(self):
        self.limpiar()

        print("--------------------------------------")
        print("Intentando agregar nuevo articulo")

        ttk.Label(self.contenido_frame, text="Nuevo Articulo").pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Nuevo Articulo", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Precio:").grid(row=4, column=0, padx=5, pady=5)
        self.entry_precio = tk.Entry(frm_form)
        self.entry_precio.grid(row=4, column=1, padx=5, pady=5)

        ttk.Button(frm_form, text="Guardar Articulo", command=self.guardar_articulo).grid(row=5, column=0, columnspan=2, pady=10)

    def guardar_articulo(self):
        print("Guardando Articulo")

        nombre = self.entry_nombre.get().strip()
        precio = self.entry_precio.get()


        if not nombre:
            messagebox.showinfo("Error", "Completa todos los datos")
            print("Error: Completa todos los datos.")
            return
        try:
            Articulo.guardar(nombre, precio)
            messagebox.showinfo("Repositor guardado correctamente: ", f"Nombre: {nombre}, Precio: {precio}\n") 
            print("--------------------------------------")
            print("Articulo guardado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo guardar el Articulo: \n {exp}")
            print("--------------------------------------")
            print("No se pudo guardar el articulo: \n", exp)
            print("--------------------------------------")