# recrear_base_window_completo.py
import os

base_window_path = "src/views/base/base_window.py"

contenido_completo = '''import tkinter as tk
from abc import ABC, abstractmethod
from tkinter import messagebox

class BaseWindow(ABC):
    """
    Clase base abstracta para todas las ventanas de la aplicación.
    Proporciona funcionalidades comunes y estructura consistente.
    """
    
    def __init__(self, root, window_title, window_size="1400x900"):
        """
        Inicializa la ventana base.
        
        Args:
            root: Ventana raíz de Tkinter
            window_title (str): Título de la ventana
            window_size (str): Tamaño de la ventana en formato "anchoxalto"
        """
        self.root = root
        self.window_title = window_title
        self.window_size = window_size
        self.components = {}  # Diccionario para componentes UI
        self.managers = {}    # Diccionario para managers
        self.data = {}        # Diccionario para datos de la ventana
        
        # Configuración inicial
        self.setup_window()
        self.init_shared_managers()
        self.build_ui()
    
    def setup_window(self):
        """Configuración básica de la ventana (común a todas)"""
        self.root.title(f"Sistema Sicar - {self.window_title}")
        self.root.geometry(self.window_size)
        
        # Configuración de grid base
        self.setup_root_grid()
        
        # Centrar ventana en pantalla
        self.center_window()
    
    def setup_root_grid(self):
        """
        Configura el grid base del root.
        Puede ser sobreescrito por ventanas específicas.
        """
        self.root.columnconfigure(0, weight=1)
        # Las filas específicas se configuran en las clases hijas
    
    def center_window(self):
        """Centra la ventana en la pantalla"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def init_shared_managers(self):
        """Inicializa managers compartidos entre todas las ventanas"""
        try:
            from src.views.managers.data_manager import DataManager
            from src.views.managers.navigation_manager import NavigationManager
            
            self.managers['data'] = DataManager()
            self.managers['navigation'] = NavigationManager(self)
            
            self.log_info("Managers compartidos inicializados correctamente")
        except ImportError as e:
            self.log_error(f"Error importando managers: {e}")
    
    @abstractmethod
    def build_ui(self):
        """
        Método abstracto que cada ventana debe implementar.
        Aquí se construye la interfaz de usuario específica.
        """
        pass
    
    @abstractmethod
    def cleanup(self):
        """
        Método abstracto para limpiar recursos antes de cerrar la ventana.
        """
        pass
    
    # ===== MÉTODOS HELPER PARA UI =====
    
    def create_frame(self, parent, row, column, **grid_options):
        """
        Crea un frame con configuración consistente.
        """
        frame = tk.Frame(parent)
        frame.grid(row=row, column=column, **grid_options)
        return frame
    
    def create_label_frame(self, parent, text, row, column, **grid_options):
        """
        Crea un LabelFrame con configuración consistente.
        """
        frame = tk.LabelFrame(parent, text=text)
        frame.grid(row=row, column=column, **grid_options)
        return frame
    
    def create_button(self, parent, text, command, **grid_options):
        """
        Crea un botón con estilo consistente.
        """
        button = tk.Button(parent, text=text, command=command)
        button.grid(**grid_options)
        return button
    
    # ===== MÉTODOS DE MENSAJES =====
    
    def show_success_message(self, message):
        """Muestra mensaje de éxito"""
        messagebox.showinfo("Éxito", message)
        self.log_info(f"Mensaje éxito: {message}")
    
    def show_error_message(self, message):
        """Muestra mensaje de error"""
        messagebox.showerror("Error", message)
        self.log_error(f"Mensaje error: {message}")
    
    def show_warning_message(self, message):
        """Muestra mensaje de advertencia"""
        messagebox.showwarning("Advertencia", message)
        self.log_warning(f"Mensaje advertencia: {message}")
    
    def ask_yes_no_question(self, title, question):
        """
        Muestra pregunta de sí/no.
        
        Returns:
            bool: True si se selecciona Sí, False si se selecciona No
        """
        return messagebox.askyesno(title, question)
    
    # ===== MÉTODOS DE LOGGING =====
    
    def log_info(self, message):
        """Log de información"""
        print(f"ℹ️  [{self.__class__.__name__}] {message}")
    
    def log_warning(self, message):
        """Log de advertencia"""
        print(f"⚠️  [{self.__class__.__name__}] {message}")
    
    def log_error(self, message, error=None):
        """Log de error"""
        error_msg = f"❌ [{self.__class__.__name__}] {message}"
        if error:
            error_msg += f" - Error: {error}"
        print(error_msg)
    
    def log_debug(self, message):
        """Log de debug"""
        print(f"🐛 [{self.__class__.__name__}] {message}")
    
    # ===== MÉTODOS DE GESTIÓN DE ESTADO =====
    
    def set_data(self, key, value):
        """Guarda datos en el estado de la ventana"""
        self.data[key] = value
    
    def get_data(self, key, default=None):
        """Obtiene datos del estado de la ventana"""
        return self.data.get(key, default)
    
    def clear_data(self):
        """Limpia todos los datos de la ventana"""
        self.data.clear()
    
    # ===== MÉTODOS DE VALIDACIÓN =====
    
    def validate_required_fields(self, fields_dict):
        """
        Valida que los campos requeridos no estén vacíos.
        
        Args:
            fields_dict (dict): Diccionario con {nombre_campo: valor}
            
        Returns:
            tuple: (bool, list) - (True si es válido, lista de errores)
        """
        errors = []
        for field_name, field_value in fields_dict.items():
            if not field_value or str(field_value).strip() == "":
                errors.append(f"El campo '{field_name}' es requerido")
        
        return len(errors) == 0, errors
    
    def validate_numeric_field(self, field_value, field_name):
        """
        Valida que un campo sea numérico.
        """
        try:
            float(field_value)
            return True, None
        except (ValueError, TypeError):
            return False, f"El campo '{field_name}' debe ser numérico"
    
    # ===== MÉTODOS DE UTILIDAD =====
    
    def schedule_task(self, delay_ms, task, *args):
        """
        Programa una tarea para ejecutar después de un delay.
        
        Args:
            delay_ms (int): Delay en milisegundos
            task (callable): Función a ejecutar
            *args: Argumentos para la función
        """
        self.root.after(delay_ms, lambda: task(*args))
    
    def update_ui(self):
        """Fuerza la actualización de la UI"""
        self.root.update_idletasks()
    
    def close_window(self):
        """Cierra la ventana de manera controlada"""
        self.cleanup()
        self.root.destroy()
'''

print("🔧 Recreando base_window.py...")
os.makedirs(os.path.dirname(base_window_path), exist_ok=True)

with open(base_window_path, 'w', encoding='utf-8') as f:
    f.write(contenido_completo)

print("✅ base_window.py recreado exitosamente")
print("📍 Archivo guardado en:", os.path.abspath(base_window_path))

# Verificar que se creó correctamente
if os.path.exists(base_window_path):
    with open(base_window_path, 'r', encoding='utf-8') as f:
        content = f.read()
        print("📏 Tamaño del archivo:", len(content), "caracteres")
        print("🔍 Contiene 'class BaseWindow':", 'class BaseWindow' in content)
        print("🔍 Contiene 'def build_ui':", 'def build_ui' in content)
else:
    print("❌ Error: No se pudo crear el archivo")