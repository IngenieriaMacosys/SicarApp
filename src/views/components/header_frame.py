import tkinter as tk
from tkinter import ttk

class HeaderFrame:
    """Frame para mostrar los datos del ticket"""
    
    def __init__(self, parent, main_window):
        self.parent = parent
        self.main_window = main_window
        self.frame = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de datos del ticket - CORREGIDO"""
        self.frame = ttk.LabelFrame(self.parent, text="Datos del Ticket", padding="10")
        self.frame.grid(row=1, column=0, sticky='ew', padx=20, pady=5)  # ✅ QUITAR columnspan=2
    
        # Configurar grid para organizar los campos
        self.frame.columnconfigure(1, weight=1)
        self.frame.columnconfigure(3, weight=1)
        # Fila 0: Cliente
        ttk.Label(self.frame, text="Cliente:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', padx=(0, 5), pady=5)
        
        cliente_entry = ttk.Entry(self.frame, 
                                 textvariable=self.main_window.cliente_text,
                                 state='readonly',
                                 width=40,
                                 font=('Arial', 10))
        cliente_entry.grid(row=0, column=1, sticky='ew', padx=(0, 20), pady=5)
        
        # Fila 0: Fecha Recepción
        ttk.Label(self.frame, text="Fecha recepción:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', padx=(0, 5), pady=5)
        
        fecha_entry = ttk.Entry(self.frame, 
                               textvariable=self.main_window.fecha_text,
                               state='readonly',
                               width=20,
                               font=('Arial', 10))
        fecha_entry.grid(row=0, column=3, sticky='ew', padx=(0, 20), pady=5)
        
        # Fila 1: Requisitor
        ttk.Label(self.frame, text="Requisitor:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', padx=(0, 5), pady=5)
        
        requisitor_entry = ttk.Entry(self.frame, 
                                    textvariable=self.main_window.requisitor_text,
                                    width=40,
                                    font=('Arial', 10))
        requisitor_entry.grid(row=1, column=1, sticky='ew', padx=(0, 20), pady=5)
        
        # Fila 1: #OC
        ttk.Label(self.frame, text="#OC:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=2, sticky='w', padx=(0, 5), pady=5)
        
        oc_entry = ttk.Entry(self.frame, 
                            textvariable=self.main_window.oc_text,
                            width=20,
                            font=('Arial', 10))
        oc_entry.grid(row=1, column=3, sticky='ew', padx=(0, 20), pady=5)
        
        # Fila 2: Vendedor
        ttk.Label(self.frame, text="Vendedor:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', padx=(0, 5), pady=5)
        
        vendedor_entry = ttk.Entry(self.frame, 
                                  textvariable=self.main_window.vendedor_text,
                                  width=40,
                                  font=('Arial', 10))
        vendedor_entry.grid(row=2, column=1, sticky='ew', padx=(0, 20), pady=5)
    
    def focus_requisitor(self):
        """Coloca el foco en el campo Requisitor"""
        # Encontrar el widget de requisitor y ponerle foco
        for widget in self.frame.winfo_children():
            if isinstance(widget, ttk.Entry) and widget.cget('textvariable') == str(self.main_window.requisitor_text):
                widget.focus()
                break