import tkinter as tk
from tkinter import ttk

class Styles:
    """Clase para gestionar los estilos de la aplicación"""
    
    def __init__(self):
        self.style = ttk.Style()
        self.configure_styles()
    
    def configure_styles(self):
        """Configura todos los estilos de la aplicación"""
        # Estilo para campos editables
        self.style.configure('Editable.TEntry', fieldbackground='light yellow')
        self.style.configure('Editable.TCombobox', fieldbackground='light yellow')
        
        # Estilo para etiquetas de cálculo
        self.style.configure('Calculo.TLabel', 
                           font=('Arial', 10, 'bold'), 
                           foreground='dark blue')
        
        # Estilo para botones principales
        self.style.configure('Accent.TButton',
                           font=('Arial', 10, 'bold'),
                           padding=(10, 5))
        # Estilo para el frame de botones
        self.style.configure('Buttons.TFrame', background='#f0f0f0')
    
         # Estilo para botón acentuado
        self.style.configure('Accent.TButton', 
                        background='#0078d4', 
                        foreground='white',
                        focuscolor='none')
    
    def get_style(self):
        """Retorna el objeto de estilos"""
        return self.style