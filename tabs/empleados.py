import tkinter as tk
from tkinter import ttk, messagebox
from controllers import empleadoController as Repositor

class EmpleadosTab(ttk.Frame):
    def __init__(self, parent, controller): #idk what the parent is
        super().__init__(parent)

        ttk.Label(self, text="Empleados").pack(pady=10)

        botones_frame = ttk.Frame(self)
        botones_frame.pack(pady=5)
        ttk.Button(botones_frame, text="Mostrar Empleados", command=self.mostrar_empleados).grid(row=0, column=0, columnspan=5, pady=10)
        ttk.Button(botones_frame, text="Agregar Empleado", command=self.agregar_empleado).grid(row=0, column=7, columnspan=5, pady=10)

        self.contenido_frame = ttk.Frame(self)
        self.contenido_frame.pack(fill="both", expand=True, padx=10, pady=10)

        Repositor.crearTabla()

    def limpiar(self):
        for widget in self.contenido_frame.winfo_children():
            widget.destroy()

    def mostrar_empleados(self):
        self.limpiar()

        self.tree = ttk.Treeview(self.contenido_frame, columns=("codigo", "nombre"), show="headings", height=10)
        self.tree.heading("codigo", text="Código")
        self.tree.column("codigo", width=8, anchor="center")
        self.tree.heading("nombre", text="Empleado")
        self.tree.column("nombre", width=100, anchor="center")
        self.tree.pack(fill="both", padx=10, pady=(10, 10), expand=True)

        try:
            listaEmpleados = Repositor.listar()
            for empleado in listaEmpleados:
                self.tree.insert("", "end", values=empleado)
            print("--------------------------------------")
            print("Empleados mostrados con éxito")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo mostrar los empleados: \n {exp}")
            print("--------------------------------------")
            print("Falló la muestra de empleados: \n", exp)
            print("--------------------------------------")

    def agregar_empleado(self):
        self.limpiar()

        print("--------------------------------------")
        print("Intentando agregar nuevo empleado")

        ttk.Label(self.contenido_frame, text="Nuevo Empleado").pack(pady=10)
        frm_form = ttk.LabelFrame(self.contenido_frame, text="Nuevo Empleado", padding=10)
        frm_form.pack(fill="x", padx=10, pady=10)

        tk.Label(frm_form, text="Nombre:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_nombre = tk.Entry(frm_form)                #se guarda como atributo de clase, sino no se puede ver de una funcion a la otra
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        ttk.Button(frm_form, text="Guardar Empleado", command=self.guardar_empleado).grid(row=5, column=0, columnspan=2, pady=10)

    def guardar_empleado(self):
        print("Guardando Empleado")

        nombre = self.entry_nombre.get().strip()

        if not nombre:
            messagebox.showinfo("Error", "Completa los datos")
            print("Error: Completa los datos.")
            return
        try:
            Repositor.guardar(nombre)  
            messagebox.showinfo("Repositor guardado correctamente: ", f"Nombre: {nombre}\n") 
            print("--------------------------------------")
            print("Empleado guardado correctamente.")
            print("--------------------------------------")
        except Exception as exp:
            messagebox.showinfo("Error", f"No se pudo guardar el empleado: \n {exp}")
            print("--------------------------------------")
            print("No se pudo guardar el empleado: \n", exp)
            print("--------------------------------------")