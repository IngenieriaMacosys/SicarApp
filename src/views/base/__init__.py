"""
Módulo base para todas las vistas de SicarApp.
Proporciona clases base y funcionalidades comunes para todas las ventanas.
"""

from .base_window import BaseWindow
from .base_manager import BaseManager

__version__ = "1.0.0"
__all__ = ['BaseWindow', 'BaseManager']

# Documentación del módulo
__doc__ = """
Base Window Module

Este módulo proporciona:
- BaseWindow: Clase base abstracta para todas las ventanas
- BaseManager: Clase base abstracta para todos los managers

Uso:
    from src.views.base import BaseWindow, BaseWindow
    
    class MiVentana(BaseWindow):
        def build_ui(self):
            # Implementar interfaz aquí
            pass
            
        def cleanup(self):
            # Limpiar recursos
            pass
"""