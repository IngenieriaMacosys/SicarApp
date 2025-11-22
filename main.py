# -*- coding: utf-8 -*-
"""
SicarApp - Sistema de Gestión de Ventas
Archivo principal de la aplicación
"""

import sys
import os
import traceback

# Agregar el directorio src al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def main():
    """Función principal de la aplicación"""
    try:
        print("🚀 Iniciando SicarApp...")
        
        # Importar después de agregar al path
        from src.views.ventas_calculo.ventas_window import VentasWindow
        
        # Crear ventana principal
        import tkinter as tk
        root = tk.Tk()
        
        # Crear aplicación
        app = VentasWindow(root)
        
        print("✅ Aplicación inicializada correctamente")
        print("✅ Iniciando loop principal...")
        
        # Iniciar aplicación
        root.mainloop()
        
    except ImportError as e:
        print(f"❌ Error de importación: {e}")
        print("💡 Verificando estructura de archivos...")
        
        # Verificar archivos críticos
        archivos_criticos = [
            'src/views/ventas_calculo/ventas_window.py',
            'src/views/base/base_window.py', 
            'src/models/sicar_model.py',
            'src/controllers/sicar_controller.py'
        ]
        
        for archivo in archivos_criticos:
            ruta_completa = os.path.join(os.path.dirname(__file__), archivo)
            if os.path.exists(ruta_completa):
                print(f"✅ {archivo} existe")
            else:
                print(f"❌ {archivo} NO existe")
                
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    main()