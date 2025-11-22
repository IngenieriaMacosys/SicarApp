"""
Script para diagnosticar problemas de importación específicos.
"""

import sys
import os

def diagnosticar_ventas_window():
    """Diagnostica específicamente el problema con VentasWindow"""
    
    # Agregar src al path
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    sys.path.append(src_path)
    
    print("🔍 Diagnóstico de VentasWindow...")
    print(f"📁 Ruta src: {src_path}")
    print("=" * 50)
    
    # Verificar que el archivo existe
    ventas_window_path = os.path.join(src_path, 'views', 'ventas_calculo', 'ventas_window.py')
    print(f"📄 Archivo ventas_window.py existe: {os.path.exists(ventas_window_path)}")
    
    if os.path.exists(ventas_window_path):
        print(f"📍 Ruta: {ventas_window_path}")
        
        # Verificar contenido del archivo
        with open(ventas_window_path, 'r', encoding='utf-8') as f:
            contenido = f.read()
            tiene_clase = 'class VentasWindow' in contenido
            print(f"📝 Contiene class VentasWindow: {tiene_clase}")
            
            if tiene_clase:
                # Buscar la línea donde se define la clase
                for i, linea in enumerate(contenido.split('\n'), 1):
                    if 'class VentasWindow' in linea:
                        print(f"   📍 Línea {i}: {linea.strip()}")
                        break
    
    print("=" * 50)
    
    # Intentar importación directa
    try:
        print("🔄 Intentando importación directa...")
        from src.views.ventas_calculo.ventas_window import VentasWindow
        print("✅ Importación directa EXITOSA")
        print(f"   Clase: {VentasWindow}")
        print(f"   Módulo: {VentasWindow.__module__}")
    except ImportError as e:
        print(f"❌ Error en importación directa: {e}")
        print("💡 Probando importación alternativa...")
        
        try:
            # Intentar importación relativa
            import importlib.util
            spec = importlib.util.spec_from_file_location("ventas_window", ventas_window_path)
            ventas_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(ventas_module)
            
            if hasattr(ventas_module, 'VentasWindow'):
                print("✅ Importación alternativa EXITOSA")
                print(f"   Clase: {ventas_module.VentasWindow}")
            else:
                print("❌ VentasWindow no encontrado en el módulo")
                print(f"   Atributos disponibles: {[attr for attr in dir(ventas_module) if not attr.startswith('_')]}")
                
        except Exception as e2:
            print(f"❌ Error en importación alternativa: {e2}")

if __name__ == "__main__":
    diagnosticar_ventas_window()