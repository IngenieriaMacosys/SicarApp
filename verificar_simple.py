# verificar_simple.py
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from src.views.ventas_calculo.ventas_window import VentasWindow
    print("🎉 ¡ÉXITO! VentasWindow se importa correctamente")
    print(f"📍 Clase: {VentasWindow}")
except ImportError as e:
    print(f"❌ FALLO: {e}")