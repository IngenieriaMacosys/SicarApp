import tkinter as tk
from tkinter import ttk

class SearchFrame:
    """Frame para la búsqueda de tickets"""
    
    def __init__(self, parent, controller, on_search_callback):
        self.parent = parent
        self.controller = controller
        self.on_search_callback = on_search_callback
        self.frame = None
        self.ticket_entry = None
        self.buscar_btn = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de búsqueda"""
        self.frame = ttk.Frame(self.parent)
        self.frame.grid(row=0, column=1, sticky='ne', padx=20, pady=20)
        
        self.create_search_field()
    
    def create_search_field(self):
        """Crea el campo de búsqueda"""
        # Etiqueta
        ttk.Label(self.frame, text="Numero de ticket", 
                 font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=2)
        
        # Campo de entrada
        self.ticket_entry_var = tk.StringVar()
        self.ticket_entry = ttk.Entry(self.frame, 
                                     textvariable=self.ticket_entry_var,
                                     width=15,
                                     font=('Arial', 10))
        self.ticket_entry.grid(row=1, column=0, sticky='w', pady=2)
        
        # Botón de búsqueda
        self.buscar_btn = ttk.Button(self.frame, 
                                    text="Buscar Ticket", 
                                    command=self.on_search_callback)
        self.buscar_btn.grid(row=1, column=1, sticky='w', pady=2, padx=(5, 0))
        
        # Bind Enter key
        self.ticket_entry.bind('<Return>', lambda event: self.on_search_callback())
    
    def get_frame(self):
        """Retorna el frame"""
        return self.frame
    
    def get_ticket_number(self):
        """Retorna el número de ticket ingresado"""
        return self.ticket_entry_var.get().strip()
    
    def clear_ticket_entry(self):
        """Limpia el campo de ticket"""
        self.ticket_entry_var.set("")
    
    def focus_ticket_entry(self):
        """Pone el foco en el campo de ticket"""
        self.ticket_entry.focus()
    
    def set_searching_state(self, searching=True):
        """Cambia el estado del botón durante la búsqueda"""
        if searching:
            self.buscar_btn.config(text="Buscando...", state='disabled')
        else:
            self.buscar_btn.config(text="Buscar Ticket", state='normal')