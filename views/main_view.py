import customtkinter as ctk
from tkinter import ttk
from controllers.inventario_controller import agregar_equipo, listar, borrar

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Gestor de Inventario")
        self.geometry("1100x600")

        # ====== FORMULARIO ======
        self.frame_form = ctk.CTkFrame(self, width=300)
        self.frame_form.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkLabel(self.frame_form, text="Registrar Equipo", font=("Arial", 18)).pack(pady=10)

        self.equipo = ctk.CTkEntry(self.frame_form, placeholder_text="Equipo")
        self.equipo.pack(pady=5)

        self.responsable = ctk.CTkEntry(self.frame_form, placeholder_text="Responsable")
        self.responsable.pack(pady=5)

        self.area = ctk.CTkEntry(self.frame_form, placeholder_text="Área")
        self.area.pack(pady=5)

        self.descripcion = ctk.CTkEntry(self.frame_form, placeholder_text="Descripción")
        self.descripcion.pack(pady=5)

        self.etiqueta = ctk.CTkEntry(self.frame_form, placeholder_text="Etiqueta")
        self.etiqueta.pack(pady=5)

        self.condicion = ctk.CTkComboBox(self.frame_form, values=["buena", "neutra", "mala"])
        self.condicion.pack(pady=5)
        self.condicion.set("buena")

        self.validacion = ctk.CTkEntry(self.frame_form, placeholder_text="Validación")
        self.validacion.pack(pady=5)

        ctk.CTkButton(self.frame_form, text="Agregar", command=self.agregar).pack(pady=10)
        ctk.CTkButton(self.frame_form, text="Eliminar", fg_color="red", command=self.eliminar).pack(pady=5)

        # ====== TABLA ======
        self.frame_table = ctk.CTkFrame(self)
        self.frame_table.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        self.tabla = ttk.Treeview(
            self.frame_table,
            columns=("id", "equipo", "responsable", "area", "descripcion", "etiqueta", "condicion", "validacion"),
            show="headings"
        )

        for col in self.tabla["columns"]:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=100)

        self.tabla.pack(fill="both", expand=True)

        ctk.CTkButton(self.frame_table, text="Actualizar", command=self.cargar_datos).pack(pady=10)

        self.cargar_datos()

    # ====== FUNCIONES ======

    def obtener_datos_form(self):
        return {
            "equipo": self.equipo.get(),
            "responsable": self.responsable.get(),
            "area": self.area.get(),
            "descripcion": self.descripcion.get(),
            "etiqueta": self.etiqueta.get(),
            "condicion": self.condicion.get(),
            "validacion": self.validacion.get()
        }

    def agregar(self):
        data = self.obtener_datos_form()
        resultado = agregar_equipo(data)

        if resultado == "ERROR_CONDICION":
            print("Condición inválida")
            return

        self.cargar_datos()
        self.limpiar()

    def eliminar(self):
        etiqueta = self.etiqueta.get()
        borrar(etiqueta)
        self.cargar_datos()

    def cargar_datos(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)

        for item in listar():
            self.tabla.insert("", "end", values=item)

    def limpiar(self):
        self.equipo.delete(0, "end")
        self.responsable.delete(0, "end")
        self.area.delete(0, "end")
        self.descripcion.delete(0, "end")
        self.etiqueta.delete(0, "end")
        self.validacion.delete(0, "end")