"""
Módulo de componentes UI reutilizables para SicarApp.
Componentes de interfaz de usuario que pueden ser usados en múltiples ventanas.
"""

from .buttons_frame import ButtonsFrame
from .calculations_frame import CalculationsFrame
from .editable_table import EditableTable
from .header_frame import HeaderFrame
from .search_frame import SearchFrame

__version__ = "1.0.0"
__all__ = [
    'ButtonsFrame',
    'CalculationsFrame', 
    'EditableTable',
    'HeaderFrame',
    'SearchFrame'
]

__doc__ = """
Componentes UI Reutilizables

Componentes disponibles:
- ButtonsFrame: Frame con botones de acción (Guardar, Limpiar, Salir)
- CalculationsFrame: Frame para mostrar cálculos financieros
- EditableTable: Tabla editable con scroll y validaciones
- HeaderFrame: Frame con información del ticket/cliente
- SearchFrame: Frame para búsqueda de tickets

Uso:
    from src.views.components import SearchFrame, HeaderFrame
    
    search_frame = SearchFrame(parent, ventana, callback_busqueda)
    header_frame = HeaderFrame(parent, ventana)
"""