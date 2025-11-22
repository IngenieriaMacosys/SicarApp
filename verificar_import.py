"""
Script para verificar que todos los imports de la estructura de vistas funcionen correctamente.
"""

import sys
import os

def verificar_imports():
    """Verifica que todos los módulos puedan importarse correctamente"""
    
    # Agregar src al path
    sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
    
    modulos_a_verificar = [
        # Módulos base
        "src.views.base",
        "src.views.base.base_window", 
        "src.views.base.base_manager",
        
        # Managers
        "src.views.managers",
        "src.views.managers.data_manager",
        "src.views.managers.navigation_manager",
        
        # Components
        "src.views.components",
        "src.views.components.buttons_frame",
        "src.views.components.calculations_frame", 
        "src.views.components.editable_table",
        "src.views.components.header_frame",
        "src.views.components.search_frame",
        
        # Ventas
        "src.views.ventas_calculo",
        "src.views.ventas_calculo.ventas_window",
        
        # Styles
        "src.views.styles"
    ]
    
    print("🔍 Verificando imports...")
    print("=" * 50)
    
    for modulo in modulos_a_verificar:
        try:
            __import__(modulo)
            print(f"✅ {modulo}")
        except ImportError as e:
            print(f"❌ {modulo}")
            print(f"   Error: {e}")
        except Exception as e:
            print(f"⚠️  {modulo} - Error inesperado: {e}")
    
    print("=" * 50)
    print("✅ Verificación completada")

if __name__ == "__main__":
    verificar_imports()