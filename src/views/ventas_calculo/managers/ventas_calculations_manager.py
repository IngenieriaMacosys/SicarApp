class VentasCalculationsManager:
    """Gestiona todos los cálculos financieros y lógica de negocio"""
    
    def __init__(self, data_manager, controller, ui_manager):
        self.data_manager = data_manager
        self.controller = controller
        self.ui_manager = ui_manager
    
    def recalcular(self):
        """Recalcula todos los valores financieros"""
        try:
            if not self.ui_manager.tabla:
                return
            
            datos_tabla = self.ui_manager.tabla.get_data()
            calculos = self.controller.calcular_finanzas(datos_tabla)
            
            # Actualizar UI
            self.data_manager.subtotal_text.set(calculos['subtotal'])
            self.data_manager.iva_text.set(calculos['iva'])
            self.data_manager.total_text.set(calculos['total'])
            self.data_manager.utilidad_text.set(calculos['utilidad'])
            self.data_manager.margen_text.set(calculos['margen'])
            
        except Exception as e:
            print(f"❌ Error en cálculos: {e}")
            self.data_manager.reset_calculations()
    
    def on_iva_change(self, event=None):
        """Maneja el cambio de porcentaje de IVA"""
        try:
            iva_seleccionado = self.data_manager.iva_seleccionado.get()
            porcentaje_iva = float(iva_seleccionado.replace('%', '').strip())
            
            success = self.controller.actualizar_porcentaje_iva(porcentaje_iva)
            
            if success:
                self.recalcular()
                print(f"✅ IVA actualizado a {porcentaje_iva}%")
            else:
                print("⚠️ No se pudo actualizar el IVA")
            
        except ValueError as e:
            print(f"❌ Valor de IVA inválido: {e}")
        except Exception as e:
            print(f"❌ Error inesperado en cambio de IVA: {e}")
    
    def on_tabla_edit(self, event=None):
        """Maneja ediciones de la tabla"""
        try:
            self.recalcular()
            if hasattr(self.controller, 'marcar_datos_modificados'):
                self.controller.marcar_datos_modificados()
        except Exception as e:
            print(f"Error en on_tabla_edit: {e}")