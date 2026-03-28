import tkinter as tk
from tkinter import messagebox
from servicios.contacto_servicio import ContactoServicio


class AppContactosEventos:
    """
    Capa UI.
    Aquí se construye la interfaz y se capturan los eventos.
    El objetivo didáctico es que el estudiante vea:
    - qué evento ocurre
    - en qué componente ocurre
    - qué acción ejecuta la interfaz
    - cómo se comunica con la capa de servicios
    """

    def __init__(self, root):
        self.root = root
        self.root.title("Mini Agenda Guiada por Eventos")
        self.root.geometry("760x560")
        self.root.resizable(False, False)

        self.servicio = ContactoServicio()

        self._crear_componentes()
        self._registrar_eventos()
        self._registrar_log("Sistema iniciado. La interfaz está lista.")

    # =========================================================
    # CONSTRUCCIÓN DE INTERFAZ
    # =========================================================
    def _crear_componentes(self):
        self.lbl_titulo = tk.Label(
            self.root,
            text="Mini Agenda de Contactos - Demostración de Eventos",
            font=("Arial", 14, "bold")
        )
        self.lbl_titulo.pack(pady=10)

        self.lbl_subtitulo = tk.Label(
            self.root,
            text="Observe la bitácora para entender qué evento se dispara.",
            fg="blue",
            font=("Arial", 10)
        )
        self.lbl_subtitulo.pack()

        # Frame principal
        self.frame_principal = tk.Frame(self.root)
        self.frame_principal.pack(pady=10, padx=10, fill="both", expand=True)

        # Panel izquierdo
        self.frame_izquierdo = tk.LabelFrame(
            self.frame_principal,
            text="Formulario de contacto",
            padx=10,
            pady=10
        )
        self.frame_izquierdo.pack(side="left", fill="both", expand=True, padx=5)

        # Panel derecho
        self.frame_derecho = tk.LabelFrame(
            self.frame_principal,
            text="Bitácora de eventos",
            padx=10,
            pady=10
        )
        self.frame_derecho.pack(side="right", fill="both", expand=True, padx=5)

        # Nombre
        self.lbl_nombre = tk.Label(self.frame_izquierdo, text="Nombre:")
        self.lbl_nombre.grid(row=0, column=0, sticky="e", padx=5, pady=5)

        self.entry_nombre = tk.Entry(self.frame_izquierdo, width=28)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        # Teléfono
        self.lbl_telefono = tk.Label(self.frame_izquierdo, text="Teléfono:")
        self.lbl_telefono.grid(row=1, column=0, sticky="e", padx=5, pady=5)

        self.entry_telefono = tk.Entry(self.frame_izquierdo, width=28)
        self.entry_telefono.grid(row=1, column=1, padx=5, pady=5)

        # Estado
        self.lbl_estado = tk.Label(
            self.frame_izquierdo,
            text="Esperando interacción del usuario...",
            fg="darkgreen",
            wraplength=260,
            justify="left"
        )
        self.lbl_estado.grid(row=2, column=0, columnspan=2, sticky="w", padx=5, pady=10)

        # Botones
        self.frame_botones = tk.Frame(self.frame_izquierdo)
        self.frame_botones.grid(row=3, column=0, columnspan=2, pady=8)

        self.btn_agregar = tk.Button(
            self.frame_botones,
            text="Agregar",
            width=12,
            command=self.agregar_contacto
        )
        self.btn_agregar.grid(row=0, column=0, padx=5)

        self.btn_limpiar = tk.Button(
            self.frame_botones,
            text="Limpiar",
            width=12,
            command=self.limpiar_campos
        )
        self.btn_limpiar.grid(row=0, column=1, padx=5)

        # Lista de contactos
        self.lbl_lista = tk.Label(self.frame_izquierdo, text="Contactos registrados:")
        self.lbl_lista.grid(row=4, column=0, columnspan=2, sticky="w", padx=5, pady=(10, 5))

        self.listbox_contactos = tk.Listbox(self.frame_izquierdo, width=38, height=10)
        self.listbox_contactos.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

        # Indicador de total
        self.lbl_total = tk.Label(self.frame_izquierdo, text="Total contactos: 0", fg="purple")
        self.lbl_total.grid(row=6, column=0, columnspan=2, sticky="w", padx=5, pady=5)

        # Bitácora
        self.text_log = tk.Text(self.frame_derecho, width=42, height=25, state="disabled")
        self.text_log.pack()

    # =========================================================
    # REGISTRO DE EVENTOS
    # =========================================================
    def _registrar_eventos(self):
        # Eventos de foco
        self.entry_nombre.bind("<FocusIn>", self.evento_focus_in_nombre)
        self.entry_nombre.bind("<FocusOut>", self.evento_focus_out_nombre)

        self.entry_telefono.bind("<FocusIn>", self.evento_focus_in_telefono)
        self.entry_telefono.bind("<FocusOut>", self.evento_focus_out_telefono)

        # Eventos de teclado
        self.entry_nombre.bind("<KeyRelease>", self.evento_keyrelease_nombre)
        self.entry_telefono.bind("<KeyRelease>", self.evento_keyrelease_telefono)

        # Enter para guardar desde el campo teléfono
        self.entry_telefono.bind("<Return>", self.evento_enter_guardar)

        # Mouse avanzado en botones
        self.btn_agregar.bind("<Enter>", self.evento_mouse_entra_agregar)
        self.btn_agregar.bind("<Leave>", self.evento_mouse_sale_agregar)
        self.btn_agregar.bind("<Button-1>", self.evento_click_izquierdo_agregar)
        self.btn_agregar.bind("<Button-3>", self.evento_click_derecho_agregar)

        # Lista
        self.listbox_contactos.bind("<Button-1>", self.evento_click_lista)
        self.listbox_contactos.bind("<Double-Button-1>", self.evento_doble_click_lista)

        # Cierre de ventana
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_aplicacion)

    # =========================================================
    # UTILIDADES UI
    # =========================================================
    def _registrar_log(self, mensaje: str):
        self.text_log.config(state="normal")
        self.text_log.insert(tk.END, f"• {mensaje}\n")
        self.text_log.see(tk.END)
        self.text_log.config(state="disabled")

    def _actualizar_total(self):
        total = self.servicio.cantidad_contactos()
        self.lbl_total.config(text=f"Total contactos: {total}")

    def _mostrar_estado(self, mensaje: str, color: str = "black"):
        self.lbl_estado.config(text=mensaje, fg=color)
        self._registrar_log(mensaje)

    # =========================================================
    # EVENTOS DE BOTONES (command)
    # =========================================================
    def agregar_contacto(self):
        """
        Evento principal del botón Agregar.
        Se ejecuta por la propiedad command del botón.
        """
        nombre = self.entry_nombre.get()
        telefono = self.entry_telefono.get()

        self._registrar_log("Se ejecutó command del botón Agregar.")
        self._registrar_log("La UI envía los datos al servicio para validación y registro.")

        try:
            contacto = self.servicio.agregar_contacto(nombre, telefono)
            self.listbox_contactos.insert(tk.END, str(contacto))
            self._actualizar_total()
            self._mostrar_estado("Contacto agregado correctamente desde la capa UI.", "green")
            self.limpiar_campos(solo_campos=True)
            self.entry_nombre.focus()
        except ValueError as e:
            self._mostrar_estado(f"Error de validación: {e}", "red")
            messagebox.showwarning("Validación", str(e))

    def limpiar_campos(self, solo_campos: bool = False):
        """
        Limpia los campos de entrada.
        """
        self.entry_nombre.delete(0, tk.END)
        self.entry_telefono.delete(0, tk.END)

        if solo_campos:
            self._registrar_log("Los campos se limpiaron automáticamente después de registrar.")
        else:
            self._mostrar_estado("Se limpiaron los campos del formulario.", "blue")

    # =========================================================
    # EVENTOS DE FOCO
    # =========================================================
    def evento_focus_in_nombre(self, event):
        self._mostrar_estado(
            "Evento <FocusIn>: el campo Nombre recibió el foco.",
            "darkorange"
        )

    def evento_focus_out_nombre(self, event):
        nombre = self.entry_nombre.get().strip()
        if not nombre:
            self._mostrar_estado(
                "Evento <FocusOut>: salió del campo Nombre y está vacío.",
                "red"
            )
        else:
            self._mostrar_estado(
                "Evento <FocusOut>: salió del campo Nombre con contenido válido.",
                "green"
            )

    def evento_focus_in_telefono(self, event):
        self._mostrar_estado(
            "Evento <FocusIn>: el campo Teléfono recibió el foco.",
            "darkorange"
        )

    def evento_focus_out_telefono(self, event):
        telefono = self.entry_telefono.get().strip()
        if telefono and len(telefono) != 10:
            self._mostrar_estado(
                "Evento <FocusOut>: el teléfono no tiene 10 dígitos.",
                "red"
            )
        else:
            self._mostrar_estado(
                "Evento <FocusOut>: revisión del campo Teléfono completada.",
                "green"
            )

    # =========================================================
    # EVENTOS DE TECLADO
    # =========================================================
    def evento_keyrelease_nombre(self, event):
        texto = self.entry_nombre.get().strip()
        tecla = event.keysym

        if len(texto) == 0:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Nombre. Campo vacío.",
                "orange"
            )
        elif len(texto) < 3:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Nombre. Texto corto.",
                "orange"
            )
        else:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Nombre. Texto aceptable.",
                "green"
            )

    def evento_keyrelease_telefono(self, event):
        texto_original = self.entry_telefono.get()
        tecla = event.keysym

        # Dejar solo números
        solo_numeros = "".join(c for c in texto_original if c.isdigit())
        if texto_original != solo_numeros:
            cursor = self.entry_telefono.index(tk.INSERT)
            self.entry_telefono.delete(0, tk.END)
            self.entry_telefono.insert(0, solo_numeros)
            self.entry_telefono.icursor(max(0, cursor - 1))

        longitud = len(self.entry_telefono.get())

        if longitud == 0:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Teléfono. Sin datos.",
                "orange"
            )
        elif longitud < 10:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Teléfono. Longitud {longitud}/10.",
                "orange"
            )
        elif longitud == 10:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Teléfono. Número completo.",
                "green"
            )
        else:
            self._mostrar_estado(
                f"Evento <KeyRelease>: tecla '{tecla}' en Teléfono. Exceso de longitud.",
                "red"
            )

    def evento_enter_guardar(self, event):
        self._registrar_log("Evento <Return>: se presionó Enter en el campo Teléfono.")
        self.agregar_contacto()

    # =========================================================
    # EVENTOS DE MOUSE
    # =========================================================
    def evento_mouse_entra_agregar(self, event):
        self.btn_agregar.config(bg="lightgreen")
        self._mostrar_estado(
            "Evento <Enter>: el mouse entró al botón Agregar.",
            "blue"
        )

    def evento_mouse_sale_agregar(self, event):
        self.btn_agregar.config(bg="SystemButtonFace")
        self._mostrar_estado(
            "Evento <Leave>: el mouse salió del botón Agregar.",
            "blue"
        )

    def evento_click_izquierdo_agregar(self, event):
        self._registrar_log("Evento <Button-1>: clic izquierdo sobre Agregar.")

    def evento_click_derecho_agregar(self, event):
        self._mostrar_estado(
            "Evento <Button-3>: clic derecho sobre Agregar. Solo demostración.",
            "purple"
        )

    def evento_mouse_entra_limpiar(self, event):
        self.btn_limpiar.config(bg="lightyellow")
        self._mostrar_estado(
            "Evento <Enter>: el mouse entró al botón Limpiar.",
            "blue"
        )

    def evento_click_lista(self, event):
        self._registrar_log("Evento <Button-1>: clic simple sobre la lista de contactos.")

    def evento_doble_click_lista(self, event):
        seleccion = self.listbox_contactos.curselection()

        if not seleccion:
            self._mostrar_estado(
                "Evento <Double-Button-1>: no hay elemento seleccionado.",
                "red"
            )
            return

        indice = seleccion[0]
        contacto = self.servicio.obtener_contacto(indice)

        self._mostrar_estado(
            "Evento <Double-Button-1>: se abrió el detalle del contacto seleccionado.",
            "green"
        )

        messagebox.showinfo(
            "Detalle del contacto",
            f"Nombre: {contacto.nombre}\nTeléfono: {contacto.telefono}"
        )

    # =========================================================
    # EVENTO DE CIERRE DE VENTANA
    # =========================================================
    def cerrar_aplicacion(self):
        self._registrar_log("Evento WM_DELETE_WINDOW: intento de cierre de la aplicación.")
        respuesta = messagebox.askyesno(
            "Salir",
            "¿Está seguro de que desea cerrar la aplicación?"
        )

        if respuesta:
            self._registrar_log("El usuario confirmó el cierre del sistema.")
            self.root.destroy()
        else:
            self._registrar_log("El usuario canceló el cierre del sistema.")