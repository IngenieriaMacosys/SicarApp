import tkinter as tk

class NavigationManager:
    """
    Manager para navegación entre ventanas.
    Gestiona la pila de ventanas y transiciones.
    """
    
    def __init__(self, ventana_actual):
        self.ventana_actual = ventana_actual
        self.ventana_stack = []  # Pila de ventanas visitadas
        self.ventana_history = []  # Historial completo
    
    def open_ventana(self, ventana_class, *args, **kwargs):
        """
        Abre una nueva ventana.
        
        Args:
            ventana_class: Clase de la ventana a abrir
            *args: Argumentos para el constructor
            **kwargs: Keyword arguments para el constructor
        """
        # Guardar ventana actual en el historial
        self.ventana_history.append({
            'class': self.ventana_actual.__class__.__name__,
            'title': getattr(self.ventana_actual, 'window_title', 'Unknown')
        })
        
        # Limpiar ventana actual si es necesario
        if hasattr(self.ventana_actual, 'cleanup'):
            self.ventana_actual.cleanup()
        
        # Guardar referencia para poder volver
        self.ventana_stack.append(self.ventana_actual)
        
        # Crear y mostrar nueva ventana
        new_root = tk.Toplevel(self.ventana_actual.root)
        new_ventana = ventana_class(new_root, *args, **kwargs)
        
        print(f"🧭 Navegando a: {ventana_class.__name__}")
        return new_ventana
    
    def go_back(self):
        """Regresa a la ventana anterior"""
        if not self.ventana_stack:
            print("⚠️  No hay ventanas anteriores en la pila")
            return None
        
        # Cerrar ventana actual
        if hasattr(self.ventana_actual, 'cleanup'):
            self.ventana_actual.cleanup()
        
        # Reactivar ventana anterior
        previous_ventana = self.ventana_stack.pop()
        
        # Traer al frente la ventana anterior
        if hasattr(previous_ventana.root, 'deiconify'):
            previous_ventana.root.deiconify()
            previous_ventana.root.lift()
            previous_ventana.root.focus_force()
        
        print(f"🧭 Regresando a: {previous_ventana.__class__.__name__}")
        return previous_ventana
    
    def open_modal(self, modal_class, *args, **kwargs):
        """
        Abre una ventana modal.
        
        Args:
            modal_class: Clase de la ventana modal
            *args: Argumentos para el constructor
            **kwargs: Keyword arguments para el constructor
        """
        modal_root = tk.Toplevel(self.ventana_actual.root)
        modal_root.transient(self.ventana_actual.root)
        modal_root.grab_set()
        
        modal = modal_class(modal_root, *args, **kwargs)
        
        # Esperar a que se cierre la modal
        self.ventana_actual.root.wait_window(modal_root)
        
        return modal
    
    def get_navigation_history(self):
        """Obtiene el historial de navegación"""
        return self.ventana_history.copy()
    
    def clear_history(self):
        """Limpia el historial de navegación"""
        self.ventana_stack.clear()
        self.ventana_history.clear()
        print("🧭 Historial de navegación limpiado")
    
    def get_current_stack_size(self):
        """Obtiene el tamaño actual de la pila"""
        return len(self.ventana_stack)