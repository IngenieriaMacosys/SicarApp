import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class SearchFrame:
    """Frame para la búsqueda de tickets - VERSIÓN CORREGIDA CON ANCHO FIJO"""
    
    def __init__(self, parent, controller, on_search_callback):
        self.parent = parent
        self.controller = controller
        self.on_search_callback = on_search_callback
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets usando grid CORREGIDO"""
        self.frame = ttk.Frame(self.parent)
        self.frame.grid(row=0, column=0, sticky='ew', padx=20, pady=5)
    
        # ✅ CONFIGURACIÓN CORREGIDA: No dar peso a las columnas
        self.frame.columnconfigure(0, weight=0)  # Cambiado de weight=1 a weight=0
    
        # Etiqueta
        label = ttk.Label(self.frame, text="Número de ticket", font=('Arial', 10, 'bold'))
        label.grid(row=0, column=0, sticky='w', pady=(0, 5))
    
        # Frame interno para entrada + botón
        input_frame = ttk.Frame(self.frame)
        input_frame.grid(row=1, column=0, sticky='w')  # Cambiado de 'ew' a 'w'
    
        # ✅ CONFIGURACIÓN CORREGIDA: Sin expansión
        input_frame.columnconfigure(0, weight=0)  # Cambiado de weight=1
        input_frame.columnconfigure(1, weight=0)  # Botón no se expande
    
        # Campo de entrada - ANCHO FIJO DE 15 CARACTERES
        self.ticket_entry_var = tk.StringVar()
        self.ticket_entry = ttk.Entry(
            input_frame, 
            textvariable=self.ticket_entry_var,
            font=('Arial', 10),
            width=15  # ✅ ESTA ES LA CLAVE: ancho fijo de 15 caracteres
        )
        self.ticket_entry.grid(row=0, column=0, sticky='w')  # Cambiado de 'ew' a 'w'
    
        # Botón de búsqueda - TAMAÑO FIJO
        self.buscar_btn = ttk.Button(
            input_frame, 
            text="Buscar Ticket", 
            command=self.on_search_callback,
            width=15
        )
        self.buscar_btn.grid(row=0, column=1, sticky='w', padx=(5, 0))  # Cambiado de 'e' a 'w'
    
        # Eventos
        self.ticket_entry.bind('<Return>', lambda event: self.on_search_click())
        self.ticket_entry.focus()
    
    # Los demás métodos se mantienen igual...
    def on_search_click(self):
        """Maneja el clic en buscar"""
        try:
            ticket_number = self.get_ticket_number()
            if not ticket_number:
                messagebox.showwarning("Advertencia", "Por favor, ingresa un número de ticket")
                self.ticket_entry.focus()
                return
            
            if not ticket_number.isdigit():
                messagebox.showwarning("Advertencia", "El número de ticket debe contener solo dígitos")
                self.ticket_entry.focus()
                return
            
            self.on_search_callback()
            
        except Exception as e:
            print(f"❌ Error en búsqueda: {e}")
    
    def get_frame(self):
        return self.frame
    
    def get_ticket_number(self):
        return self.ticket_entry_var.get().strip()
    
    def clear_ticket_entry(self):
        self.ticket_entry_var.set("")
        self.ticket_entry.focus()
    
    def focus_ticket_entry(self):
        self.ticket_entry.focus()
    
    def set_searching_state(self, searching=True):
        if searching:
            self.buscar_btn.config(text="Buscando...", state='disabled')
            self.ticket_entry.config(state='disabled')
        else:
            self.buscar_btn.config(text="Buscar Ticket", state='normal')
            self.ticket_entry.config(state='normal')
    
    def set_ticket_number(self, ticket_number):
        self.ticket_entry_var.set(str(ticket_number))
    
    def is_searching(self):
        return self.buscar_btn['state'] == 'disabled'