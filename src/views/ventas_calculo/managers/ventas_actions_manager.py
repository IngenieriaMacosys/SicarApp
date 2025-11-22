from tkinter import messagebox

class VentasActionsManager:
    """Gestiona todas las acciones y eventos de la aplicación"""
    
    def __init__(self, data_manager, calculations_manager, ui_manager, controller, main_window):
        self.data_manager = data_manager
        self.calculations_manager = calculations_manager
        self.ui_manager = ui_manager
        self.controller = controller
        self.main_window = main_window
    
    # ===== ACCIONES DE BÚSQUEDA =====
    
    def buscar_ticket_manager(self):
        """Busca un ticket usando el manager"""
        if 'ticket' in self.main_window.managers:
            numero_ticket = self.ui_manager.components['search'].get_ticket_number()
            return self.main_window.managers['ticket'].buscar_ticket(numero_ticket)
        else:
            self.dummy_buscar_ticket()
            return False
    
    def limpiar_busqueda_manager(self):
        """Limpia la búsqueda usando el manager"""
        if 'ticket' in self.main_window.managers:
            self.main_window.managers['ticket'].limpiar_busqueda()
        else:
            self.dummy_limpiar()
    
    def actualizar_datos_ticket(self, resultado):
        """Actualiza la UI con los datos del ticket encontrado"""
        ticket_info = resultado['ticket_info']
        self.data_manager.update_ticket_data(ticket_info)
        self.ui_manager.cargar_productos_tabla(resultado['productos'])
        self.calculations_manager.recalcular()
    
    # ===== ACCIONES DE GUARDADO =====
    
    def guardar_datos(self):
        """Guarda los datos en la base de datos destino"""
        try:
            # Verificar precondiciones
            if not self.controller.estado.get('ticket_actual'):
                self.show_error_message("No hay un ticket cargado para guardar")
                return False
            
            if not self.ui_manager.tabla:
                self.show_error_message("No hay datos para guardar")
                return False
            
            # Obtener datos
            datos_tabla = self.ui_manager.tabla.get_data()
            if not datos_tabla:
                self.show_warning_message("No hay productos en la tabla para guardar")
                return False
            
            datos_formulario = self.data_manager.get_form_data()
            
            # Validar campos obligatorios
            campos_faltantes = []
            if not datos_formulario['requisitor']:
                campos_faltantes.append("Requisitor")
            if not datos_formulario['oc']:
                campos_faltantes.append("#OC")
            if not datos_formulario['vendedor']:
                campos_faltantes.append("Vendedor")
            
            if campos_faltantes:
                mensaje_error = f"Por favor complete los campos obligatorios:\n" + "\n".join(f"• {campo}" for campo in campos_faltantes)
                self.show_warning_message(mensaje_error)
                return False
            
            # Preparar datos completos
            calculos_actuales = {
                'subtotal': self.data_manager.subtotal_text.get(),
                'iva': self.data_manager.iva_text.get(),
                'total': self.data_manager.total_text.get(),
                'utilidad': self.data_manager.utilidad_text.get(),
                'margen': self.data_manager.margen_text.get(),
                'porcentaje_iva': self.data_manager.iva_seleccionado.get(),
                'valores_numericos': self.controller.calcular_finanzas(datos_tabla).get('valores_numericos', {})
            }
            
            datos_venta = {
                'ticket': self.controller.estado.get('ticket_actual'),
                'formulario': datos_formulario,
                'productos': datos_tabla,
                'calculos': calculos_actuales
            }
            
            # Llamar al controller para guardar
            resultado = self.controller.guardar_venta(datos_venta)
            
            if resultado.get('exito'):
                self.show_success_message("✅ Datos guardados exitosamente en la base de datos!")
                return True
            else:
                error_msg = resultado.get('error', 'Error desconocido al guardar')
                self.show_error_message(f"❌ Error al guardar: {error_msg}")
                return False
            
        except Exception as e:
            error_msg = f"Error inesperado al guardar: {str(e)}"
            self.show_error_message(error_msg)
            return False
    
    # ===== ACCIONES DE LIMPIEZA =====
    
    def limpiar_datos(self):
        """Limpia todos los datos de la UI"""
        self.data_manager.clear_all_data()
        self.ui_manager.limpiar_tabla()
        if hasattr(self.controller, 'limpiar_estado'):
            self.controller.limpiar_estado()
    
    # ===== DELEGACIÓN DE MÉTODOS =====
    
    def on_tabla_edit(self, event=None):
        """Delega a calculations_manager"""
        self.calculations_manager.on_tabla_edit(event)
    
    def on_iva_change(self, event=None):
        """Delega a calculations_manager"""
        self.calculations_manager.on_iva_change(event)
    
    # ===== MÉTODOS DE MENSAJES =====
    
    def show_success_message(self, message):
        """Muestra mensaje de éxito"""
        messagebox.showinfo("Éxito", message)
    
    def show_error_message(self, message):
        """Muestra mensaje de error"""
        messagebox.showerror("Error", message)
    
    def show_warning_message(self, message):
        """Muestra mensaje de advertencia"""
        messagebox.showwarning("Advertencia", message)
    
    def show_info_message(self, message):
        """Muestra mensaje informativo"""
        messagebox.showinfo("Información", message)
    
    # ===== MÉTODOS TEMPORALES (DUMMY) =====
    
    def dummy_buscar_ticket(self):
        """Método temporal para búsqueda"""
        self.show_info_message("Función de búsqueda - Por implementar")
    
    def dummy_limpiar(self):
        """Método temporal para limpiar"""
        self.show_info_message("Función limpiar - Por implementar")