"""
Módulo de vistas para SicarApp.
Contiene todas las interfaces de usuario, componentes y managers.
"""

__version__ = "1.0.0"
__author__ = "SicarApp Team"

# Importaciones principales para facilitar el acceso
from . import base
from . import managers
from . import components
from . import ventas_calculo

# Importar estilos globales
from .styles import Styles

# Exportar módulos principales
__all__ = [
    'base',
    'managers', 
    'components',
    'ventas_calculo',
    'Styles'
]

# Log de inicialización
print("✅ Módulo de vistas cargado correctamente")