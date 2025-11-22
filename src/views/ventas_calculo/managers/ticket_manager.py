class TicketManager:
    """Manager para búsqueda y gestión de tickets"""
    
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.log_debug("TicketManager inicializado")
    
    def buscar_ticket(self, numero_ticket):
        """Busca un ticket por número"""
        try:
            if not numero_ticket:
                self.ventana.show_warning_message("Por favor, ingresa un número de ticket")
                return False
            
            # Obtener componente de búsqueda
            search_component = self.ventana.components['search']
            search_component.set_searching_state(True)
            self.ventana.update_ui()
            
            # Buscar en el controlador
            resultado = self.ventana.controller.buscar_ticket(numero_ticket)
            
            if 'error' in resultado:
                self.ventana.limpiar_datos()
                self.ventana.show_error_message(resultado['error'])
                return False
            else:
                self.ventana.actualizar_datos_ticket(resultado)
                self.ventana.show_success_message(resultado['mensaje'])
                self.ventana.components['header'].focus_requisitor()
                return True
                
        except Exception as e:
            self.ventana.limpiar_datos()
            self.ventana.show_error_message(f"No se pudo buscar el ticket: {e}")
            return False
        finally:
            if 'search' in self.ventana.components:
                self.ventana.components['search'].set_searching_state(False)
    
    def limpiar_busqueda(self):
        """Limpia la búsqueda actual"""
        self.ventana.components['search'].clear_ticket_entry()
        self.ventana.limpiar_datos()
        self.ventana.components['search'].focus_ticket_entry()
        self.ventana.log_debug("Búsqueda limpiada")