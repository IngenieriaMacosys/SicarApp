import tkinter as tk
from tkinter import ttk

class CalculationsFrame:
    """Frame para mostrar los cálculos financieros - VERSIÓN CORREGIDA"""
    
    def __init__(self, parent, main_window, on_iva_callback):
        self.parent = parent
        self.main_window = main_window
        self.on_iva_callback = on_iva_callback
        self.frame = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de cálculos - CORREGIDO"""
        # Frame de cálculos
        self.frame = ttk.LabelFrame(self.parent, text="Cálculos Financieros", padding="10")
        
        # ✅ CORRECCIÓN: Grid en posición consistente
        self.frame.grid(row=0, column=0, sticky='w', padx=20, pady=5)
        
        # ✅ CORRECCIÓN: Configurar grid para mejor organización
        self.frame.columnconfigure(1, weight=1)
        self.frame.columnconfigure(3, weight=1)
        
        # Fila 0: Selector de IVA y Subtotal
        ttk.Label(self.frame, text="IVA:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', padx=(0, 5), pady=5)
        
        iva_combobox = ttk.Combobox(self.frame, 
                                   textvariable=self.main_window.iva_seleccionado,
                                   values=['0%', '8%', '16%'],
                                   state='readonly',
                                   width=8,  # ✅ Tamaño consistente
                                   font=('Arial', 10))
        iva_combobox.grid(row=0, column=1, sticky='w', padx=(0, 20), pady=5)
        iva_combobox.bind('<<ComboboxSelected>>', self.on_iva_callback)
        
        ttk.Label(self.frame, text="Subtotal:", 
                 font=('Arial', 10, 'bold')).grid(row=0, column=2, sticky='w', padx=(0, 5), pady=5)
        
        subtotal_label = ttk.Label(self.frame, 
                                  textvariable=self.main_window.subtotal_text,
                                  font=('Arial', 10, 'bold'),
                                  foreground='green',
                                  width=12)  # ✅ Ancho fijo para alineación
        subtotal_label.grid(row=0, column=3, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 1: IVA y Total
        ttk.Label(self.frame, text="IVA:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=0, sticky='w', padx=(0, 5), pady=5)
        
        iva_label = ttk.Label(self.frame, 
                             textvariable=self.main_window.iva_text,
                             font=('Arial', 10, 'bold'),
                             foreground='blue',
                             width=12)
        iva_label.grid(row=1, column=1, sticky='w', padx=(0, 20), pady=5)
        
        ttk.Label(self.frame, text="Total:", 
                 font=('Arial', 10, 'bold')).grid(row=1, column=2, sticky='w', padx=(0, 5), pady=5)
        
        total_label = ttk.Label(self.frame, 
                               textvariable=self.main_window.total_text,
                               font=('Arial', 10, 'bold'),
                               foreground='red',
                               width=12)
        total_label.grid(row=1, column=3, sticky='w', padx=(0, 20), pady=5)
        
        # Fila 2: Utilidad y Margen
        ttk.Label(self.frame, text="Utilidad:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', padx=(0, 5), pady=5)
        
        utilidad_label = ttk.Label(self.frame, 
                                  textvariable=self.main_window.utilidad_text,
                                  font=('Arial', 10, 'bold'),
                                  foreground='green',
                                  width=12)
        utilidad_label.grid(row=2, column=1, sticky='w', padx=(0, 20), pady=5)
        
        ttk.Label(self.frame, text="Margen:", 
                 font=('Arial', 10, 'bold')).grid(row=2, column=2, sticky='w', padx=(0, 5), pady=5)
        
        margen_label = ttk.Label(self.frame, 
                                textvariable=self.main_window.margen_text,
                                font=('Arial', 10, 'bold'),
                                foreground='blue',
                                width=12)
        margen_label.grid(row=2, column=3, sticky='w', padx=(0, 20), pady=5)
    
    def update_calculations(self, calculos):
        """Actualiza los cálculos en la UI - MÉTODO NUEVO"""
        try:
            if calculos:
                self.main_window.subtotal_text.set(calculos.get('subtotal', '$0.00'))
                self.main_window.iva_text.set(calculos.get('iva', '$0.00'))
                self.main_window.total_text.set(calculos.get('total', '$0.00'))
                self.main_window.utilidad_text.set(calculos.get('utilidad', '$0.00'))
                self.main_window.margen_text.set(calculos.get('margen', '0.00%'))
        except Exception as e:
            print(f"❌ Error actualizando cálculos: {e}")