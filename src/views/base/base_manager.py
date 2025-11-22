from abc import ABC, abstractmethod

class BaseManager(ABC):
    """
    Clase base abstracta para todos los managers.
    Proporciona funcionalidades comunes para la gestión de componentes.
    """
    
    def __init__(self, ventana):
        """
        Inicializa el manager base.
        
        Args:
            ventana: Instancia de la ventana que usa este manager
        """
        self.ventana = ventana
        self.setup()
    
    @abstractmethod
    def setup(self):
        """
        Método abstracto para configuración inicial del manager.
        Debe ser implementado por cada manager específico.
        """
        pass
    
    @abstractmethod
    def cleanup(self):
        """
        Método abstracto para limpiar recursos del manager.
        """
        pass
    
    # ===== MÉTODOS DE LOGGING =====
    
    def log_info(self, message):
        """Log de información consistente"""
        print(f"ℹ️  [{self.__class__.__name__}] {message}")
    
    def log_warning(self, message):
        """Log de advertencia consistente"""
        print(f"⚠️  [{self.__class__.__name__}] {message}")
    
    def log_error(self, message, error=None):
        """Log de error consistente"""
        error_msg = f"❌ [{self.__class__.__name__}] {message}"
        if error:
            error_msg += f" - Error: {error}"
        print(error_msg)
    
    def log_debug(self, message):
        """Log de debug consistente"""
        print(f"🐛 [{self.__class__.__name__}] {message}")
    
    # ===== MÉTODOS DE GESTIÓN DE ESTADO =====
    
    def set_ventana_data(self, key, value):
        """Guarda datos en el estado de la ventana"""
        self.ventana.set_data(key, value)
    
    def get_ventana_data(self, key, default=None):
        """Obtiene datos del estado de la ventana"""
        return self.ventana.get_data(key, default)
    
    # ===== MÉTODOS DE UTILIDAD =====
    
    def show_success_message(self, message):
        """Muestra mensaje de éxito a través de la ventana"""
        self.ventana.show_success_message(message)
    
    def show_error_message(self, message):
        """Muestra mensaje de error a través de la ventana"""
        self.ventana.show_error_message(message)
    
    def show_warning_message(self, message):
        """Muestra mensaje de advertencia a través de la ventana"""
        self.ventana.show_warning_message(message)
    
    def ask_yes_no_question(self, title, question):
        """Hace pregunta sí/no a través de la ventana"""
        return self.ventana.ask_yes_no_question(title, question)
    
    def schedule_task(self, delay_ms, task, *args):
        """Programa tarea a través de la ventana"""
        self.ventana.schedule_task(delay_ms, task, *args)
    
    def update_ui(self):
        """Actualiza la UI a través de la ventana"""
        self.ventana.update_ui()