# verificar_final.py
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def verificar_import_final():
    print("🔍 Verificación final de imports...")
    print("=" * 50)
    
    # Verificar que el módulo existe
    try:
        import src.views.ventas_calculo
        print("✅ Módulo ventas_calculo importable")
    except Exception as e:
        print(f"❌ Error importando módulo: {e}")
        return False
    
    # Verificar que VentasWindow está en el módulo
    try:
        from src.views.ventas_calculo import VentasWindow
        print("✅ VentasWindow importable desde módulo")
        print(f"   Clase: {VentasWindow}")
        return True
    except ImportError as e:
        print(f"❌ Error importando VentasWindow: {e}")
        
        # Diagnóstico adicional
        try:
            # Verificar qué hay en el módulo
            import src.views.ventas_calculo as mod
            print(f"   Contenido del módulo: {[x for x in dir(mod) if not x.startswith('_')]}")
        except:
            pass
            
        return False

if __name__ == "__main__":
    if verificar_import_final():
        print("🎉 ¡Todo listo! Ejecuta main.py")
    else:
        print("❌ Hay problemas que resolver")