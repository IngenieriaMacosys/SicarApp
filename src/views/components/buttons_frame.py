import tkinter as tk
from tkinter import ttk

class ButtonsFrame:
    """Frame para los botones de acción"""
    
    def __init__(self, parent, on_save_callback, on_clear_callback, on_quit_callback):
        self.parent = parent
        self.on_save_callback = on_save_callback
        self.on_clear_callback = on_clear_callback
        self.on_quit_callback = on_quit_callback
        self.frame = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de botones"""
        # Frame simple para botones
        self.frame = ttk.Frame(self.parent)
        
        # Botones compactos
        btn_guardar = ttk.Button(self.frame, 
                               text="💾 Guardar",
                               command=self.on_save_callback,
                               width=12)
        btn_guardar.grid(row=0, column=0, padx=2)
        
        btn_limpiar = ttk.Button(self.frame, 
                               text="🧹 Limpiar", 
                               command=self.on_clear_callback,
                               width=10)
        btn_limpiar.grid(row=0, column=1, padx=2)
        
        btn_salir = ttk.Button(self.frame, 
                             text="🚪 Salir", 
                             command=self.on_quit_callback,
                             width=10)
        btn_salir.grid(row=0, column=2, padx=2)
    
    def get_frame(self):
        """Retorna el frame"""
        return self.frame