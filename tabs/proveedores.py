import tkinter as tk
from tkinter import ttk, messagebox
from controllers import proveedorController as Proveedor

class ProveedoresTab(ttk.Frame):
    def __init__(self, parent, controller): #idk what the parent is
        super().__init__(parent)

        ttk.Label(self, text="Proveedores").pack(pady=10)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(pady=5)
        ttk.Button(botones_frame, text="Mostrar Proveedores", command=self.mostrar_proveedores).grid(row=0, column=0, columnspan=5, pady=10)
        ttk.Button(botones_frame, text="Agregar Proveedor", command=self.agregar_proveedor).grid(row=0, column=7, columnspan=5, pady=10)
        self.BotonEditar = ttk.Button(botones_frame, text="Editar Proveedor", state="disabled", command=self.editar_proveedor)
        self.BotonEditar.grid(row=0, column=13, columnspan=5, pady=10)
        self.BotonEliminar = ttk.Button(botones_frame, text="Eliminar Proveedor", state="disabled", command=self.eliminar_proveedor)
        self.BotonEliminar.grid(row=0, column=19, columnspan=5, pady=10)

        self.contenido_frame = ttk.Frame(self)
        self.contenido_frame.pack(fill="both", expand=True, padx=10, pady=10)

        Proveedor.crearTabla()

    def limpiar(self):
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()

    def agregar_proveedor(self):
        self.limpiar()

        print("--------------------------------------")
        print("Intentando agregar nuevo proveedor")
        print("--------------------------------------")

        ttk.Label(self.contenido_frame, text="Nuevo Proveedor").pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Nuevo Proveedor", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Localidad:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_localidad = tk.Entry(frm_form)
        self.entry_localidad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Condicion (%):").grid(row=2, column=0, padx=5, pady=5)
        self.entry_condicion = tk.Entry(frm_form)
        self.entry_condicion.grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(frm_form, text="Guardar Proveedor", command=self.guardar_proveedor).grid(row=5, column=0, columnspan=2, pady=10)

    def guardar_proveedor(self):
        print("Guardando Proveedor")

        nombre = self.entry_nombre.get().strip()
        localidad = self.entry_localidad.get().strip()
        condicion = self.entry_condicion.get()

        if not nombre or not localidad or not condicion:
            messagebox.showinfo("Error", "Completa los datos")
            print("Error: Completa los datos.")
            return
        try:
            Proveedor.guardar(nombre, localidad, condicion)
            messagebox.showinfo("Proveedor guardado correctamente: ",
                f"Nombre: {nombre}\n"
                f"Localidad: {localidad}\n"
                f"Condición: {condicion}"
            )  
            print("--------------------------------------")
            print("Proveedor guardado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo guardar el Proveedor: \n {exp}")
            print("--------------------------------------")
            print("No se pudo guardar el proveedor: \n", exp)
            print("--------------------------------------")

    def mostrar_proveedores(self):
        self.limpiar()

        self.tree = ttk.Treeview(self.contenido_frame, columns=("codigo", "nombre", "localidad", "condicion"), show="headings", height=10)
        self.tree.heading("codigo", text="Codigo")
        self.tree.column("codigo", width=8, anchor="center")
        self.tree.heading("nombre", text="Proveedor")
        self.tree.column("nombre", width=100, anchor="center")
        self.tree.heading("localidad", text="Localidad")
        self.tree.column("localidad", width=100, anchor="center")
        self.tree.heading("condicion", text="Condicion")
        self.tree.column("condicion", width=100, anchor="center")
        self.tree.pack(fill="both", padx=10, pady=(10, 10), expand=True)

        self.tree.bind("<<TreeviewSelect>>", self.seleccionar_proveedor)
        
        try:
            listaProveedores = Proveedor.listar()
            for proveedor in listaProveedores:
                self.tree.insert("", "end", values=proveedor)
            print("--------------------------------------")
            print("Proveedores mostrados con exito")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo mostrar los proveedores: \n {exp}")
            print("--------------------------------------")
            print("Falló la muestra de proveedores: \n", exp)
            print("--------------------------------------")


    def seleccionar_proveedor(self, event):
        seleccion = self.tree.selection()

        item = self.tree.item(seleccion)
        valores = item["values"]
        self.proveedorSeleccionado = Proveedor.Proveedor(valores[0], valores[1], valores[2], valores[3])
        if self.proveedorSeleccionado:
            self.BotonEditar.config(state="normal")
            self.BotonEliminar.config(state="normal")

    def editar_proveedor(self):
        self.limpiar()

        print("--------------------------------------")
        print(f"Editando proveedor: {self.proveedorSeleccionado.nombre}")
        print("--------------------------------------")


        ttk.Label(self.contenido_frame, text="Editar Proveedor").pack(pady=10)
        ttk.Label(self.contenido_frame, 
                  text=f"Nombre actual: {self.proveedorSeleccionado.nombre} \n Localidad actual: {self.proveedorSeleccionado.localidad} \n Condicion actual: {self.proveedorSeleccionado.condicion}"
                  ).pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Editar Proveedor", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frm_form)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Localidad:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_localidad = tk.Entry(frm_form)
        self.entry_localidad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frm_form, text="Condicion (%):").grid(row=2, column=0, padx=5, pady=5)
        self.entry_condicion = tk.Entry(frm_form)
        self.entry_condicion.grid(row=2, column=1, padx=5, pady=5)

        ttk.Button(frm_form, text="Actualizar Proveedor", command=self.actualizar_proveedor).grid(row=5, column=0, columnspan=2, pady=10)

    def actualizar_proveedor(self):
        print("Actualizando Proveedor")

        nombre = self.entry_nombre.get().strip()
        localidad = self.entry_localidad.get().strip()
        condicion = self.entry_condicion.get()

        proveedorActualizado = Proveedor.Proveedor(self.proveedorSeleccionado.dbID, nombre, localidad, condicion)

        if not nombre or not localidad or not condicion:
            messagebox.showinfo("Error", "Completa todos los datos")
            print("Error: Datos imcompletos.")
            return
        try:
            Proveedor.actualizar(proveedorActualizado.dbID, nombre, localidad, condicion)
            messagebox.showinfo("Proveedor actualizado correctamente: ",
                f"Nombre: {proveedorActualizado.nombre}\n"
                f"Localidad: {proveedorActualizado.localidad}\n"
                f"Condición: {proveedorActualizado.condicion}"
            )  
            print("--------------------------------------")
            print(f"Proveedor {proveedorActualizado.nombre} actualizado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo actualizar el Proveedor: \n {exp}")
            print("--------------------------------------")
            print("No se pudo actualizar el proveedor: \n", exp)
            print("--------------------------------------")

    def eliminar_proveedor(self):
        self.limpiar()
        print("--------------------------------------")
        print("Eliminando proveedor")
        print("--------------------------------------")
        eliminadoID =self.proveedorSeleccionado.dbID
        try:
            Proveedor.eliminar(eliminadoID)
            messagebox.showinfo(f"Proveedor eliminado: {self.proveedorSeleccionado.nombre}")
            print("--------------------------------------")
            print(f"Proveedor eliminado: {self.proveedorSeleccionado.nombre}")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo eliminar el Proveedor: \n {exp}")
            print("--------------------------------------")
            print("No se pudo eliminar el proveedor: \n", exp)
            print("--------------------------------------")