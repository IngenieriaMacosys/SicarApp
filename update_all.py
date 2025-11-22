# update_imports.py
import os
import re

def update_all_imports():
    """Actualiza automáticamente todos los imports del proyecto"""
    
    # 1. Primero creamos la estructura de carpetas
    create_new_structure()
    
    # 2. Movemos el archivo
    move_main_window()
    
    # 3. Actualizamos imports en todos los archivos
    update_imports_in_files()
    
    print("✅ ¡Estructura actualizada automáticamente!")

def create_new_structure():
    """Crea la nueva estructura de carpetas"""
    folders = [
        "src/views/ventas_calculo",
        "src/views/ventas_calculo/sub_views", 
        "src/views/otras_ventanas"
    ]
    
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        # Crear __init__.py en cada carpeta
        init_file = os.path.join(folder, "__init__.py")
        open(init_file, 'a').close()
    
    print("✅ Estructura de carpetas creada")

def move_main_window():
    """Mueve y renombra main_window.py"""
    old_path = "src/views/main_window.py"
    new_path = "src/views/ventas_calculo/ventas_window.py"
    
    if os.path.exists(old_path):
        # Leer contenido
        with open(old_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Renombrar la clase en el contenido
        content = content.replace("class VentasWindow", "class VentasWindow")
        content = content.replace("VentasWindow(", "VentasWindow(")
        
        # Guardar en nueva ubicación
        with open(new_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        # Opcional: eliminar el archivo viejo
        os.remove(old_path)
        print("✅ Archivo movido y renombrado")
    else:
        print("⚠️  main_window.py no encontrado")

def update_imports_in_files():
    """Actualiza imports en todos los archivos Python"""
    python_files = []
    
    # Buscar todos los archivos .py
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".py"):
                python_files.append(os.path.join(root, file))
    
    # Patrones de búsqueda y reemplazo
    patterns = [
        (r'from\s+src\.views\.main_window\s+import\s+\w*', 
         'from src.views.ventas_calculo.ventas_window import VentasWindow'),
        
        (r'from\s+\.?views\.main_window\s+import\s+\w*', 
         'from .ventas_calculo.ventas_window import VentasWindow'),
        
        (r'import\s+src\.views\.main_window', 
         'import src.views.ventas_calculo.ventas_window'),
        
        (r'VentasWindow\b', 'VentasWindow')  # Cambiar nombre de clase
    ]
    
    for file_path in python_files:
        update_file_imports(file_path, patterns)

def update_file_imports(file_path, patterns):
    """Actualiza imports en un archivo específico"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Aplicar todos los patrones de reemplazo
        for pattern, replacement in patterns:
            content = re.sub(pattern, replacement, content)
        
        # Solo guardar si hubo cambios
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ Actualizado: {file_path}")
            
    except Exception as e:
        print(f"❌ Error en {file_path}: {e}")

if __name__ == "__main__":
    update_all_imports()