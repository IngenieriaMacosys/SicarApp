import tkinter as tk
from tkinter import ttk

class CalculationsFrame:
    """Frame para mostrar los cálculos financieros"""
    
    def __init__(self, parent, main_window, on_iva_callback):
        self.parent = parent
        self.main_window = main_window
        self.on_iva_callback = on_iva_callback
        self.frame = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de cálculos"""
        # Frame de cálculos
        self.frame = ttk.LabelFrame(self.parent, text="Cálculo", padding="10")
        self.frame.grid(row=3, column=0, sticky='w', padx=20, pady=5)
        
        # Configurar grid para organizar los campos
        self.frame.columnconfigure(1, weight=1)
        self.frame.columnconfigure(3, weight=1)
        
        # Fila 0: Selector de IVA
        ttk.Label(self.frame, text="IVA:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', padx=(0, 5), pady=5)
        
        iva_combobox = ttk.Combobox(self.frame, 
                                   textvariable=self.main_window.iva_seleccionado,
                                   values=['0%', '8%', '16%'],  # AGREGAMOS 0%
                                   state='readonly',
                                   width=10,
                                   font=('Arial', 10))
        iva_combobox.grid(row=0, column=1, sticky='w', padx=(0, 20), pady=5)
        iva_combobox.bind('<<ComboboxSelected>>', self.on_iva_callback)
        
        # Fila 0: Subtotal
        ttk.Label(self.frame, text="Subtotal:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', padx=(0, 5), pady=5)
        
        subtotal_label = ttk.Label(self.frame, 
                                  textvariable=self.main_window.subtotal_text,
                                  font=('Arial', 10, 'bold'),
                                  foreground='green')
        subtotal_label.grid(row=0, column=3, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 1: IVA
        ttk.Label(self.frame, text="IVA:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', padx=(0, 5), pady=5)
        
        iva_label = ttk.Label(self.frame, 
                             textvariable=self.main_window.iva_text,
                             font=('Arial', 10, 'bold'),
                             foreground='blue')
        iva_label.grid(row=1, column=1, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 1: Total
        ttk.Label(self.frame, text="Total:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=2, sticky='w', padx=(0, 5), pady=5)
        
        total_label = ttk.Label(self.frame, 
                               textvariable=self.main_window.total_text,
                               font=('Arial', 10, 'bold'),
                               foreground='red')
        total_label.grid(row=1, column=3, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 2: Utilidad
        ttk.Label(self.frame, text="Utilidad:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', padx=(0, 5), pady=5)
        
        utilidad_label = ttk.Label(self.frame, 
                                  textvariable=self.main_window.utilidad_text,
                                  font=('Arial', 10, 'bold'),
                                  foreground='green')
        utilidad_label.grid(row=2, column=1, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 2: Margen
        ttk.Label(self.frame, text="Margen:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=2, sticky='w', padx=(0, 5), pady=5)
        
        margen_label = ttk.Label(self.frame, 
                                textvariable=self.main_window.margen_text,
                                font=('Arial', 10, 'bold'),
                                foreground='blue')
        margen_label.grid(row=2, column=3, sticky='w', padx=(0, 20), pady=5)