import tkinter as tk
from typing import Dict, Any, List

class VentasDataManager:
    """Gestiona todas las variables de datos y estado de VentasWindow"""
    
    def __init__(self, model, controller):
        self.model = model
        self.controller = controller
        self.proveedores = []
        self._setup_variables()
    
    def _setup_variables(self):
        """Inicializa todas las variables de datos"""
        # Variables del formulario
        self.cliente_text = tk.StringVar(value="")
        self.fecha_text = tk.StringVar(value="")
        self.requisitor_text = tk.StringVar(value="")
        self.oc_text = tk.StringVar(value="")
        self.vendedor_text = tk.StringVar(value="")
        
        # Variables de cálculos
        self.subtotal_text = tk.StringVar(value="$0.00")
        self.iva_text = tk.StringVar(value="$0.00")
        self.total_text = tk.StringVar(value="$0.00")
        self.utilidad_text = tk.StringVar(value="$0.00")
        self.margen_text = tk.StringVar(value="0.00%")
        self.iva_seleccionado = tk.StringVar(value="8%")
    
    def get_form_data(self) -> Dict[str, str]:
        """Retorna datos del formulario para guardar"""
        return {
            'cliente': self.cliente_text.get(),
            'fecha_recepcion': self.fecha_text.get(),
            'requisitor': self.requisitor_text.get().strip(),
            'oc': self.oc_text.get().strip(),
            'vendedor': self.vendedor_text.get().strip()
        }
    
    def update_ticket_data(self, ticket_info: Dict[str, Any]):
        """Actualiza datos del ticket en la UI"""
        self.cliente_text.set(ticket_info.get('cliente', ''))
        self.fecha_text.set(ticket_info.get('fecha_recepcion', ''))
        self.requisitor_text.set("")
        self.oc_text.set("")
        self.vendedor_text.set("")
    
    def clear_all_data(self):
        """Limpia todos los datos"""
        self.cliente_text.set("")
        self.fecha_text.set("")
        self.requisitor_text.set("")
        self.oc_text.set("")
        self.vendedor_text.set("")
        self.reset_calculations()
    
    def reset_calculations(self):
        """Resetea cálculos a valores por defecto"""
        if hasattr(self.controller, '_get_valores_financieros_por_defecto'):
            valores_default = self.controller._get_valores_financieros_por_defecto()
            self.subtotal_text.set(valores_default['subtotal'])
            self.iva_text.set(valores_default['iva'])
            self.total_text.set(valores_default['total'])
            self.utilidad_text.set(valores_default['utilidad'])
            self.margen_text.set(valores_default['margen'])
        else:
            # Valores por defecto si el método no existe
            self.subtotal_text.set("$0.00")
            self.iva_text.set("$0.00")
            self.total_text.set("$0.00")
            self.utilidad_text.set("$0.00")
            self.margen_text.set("0.00%")
    
    def actualizar_proveedores(self) -> bool:
        """Actualiza la lista de proveedores"""
        try:
            if not hasattr(self.model, 'proveedores_manager'):
                self.proveedores = ['Proveedor A', 'Proveedor B']
                return False
            
            proveedores_desde_modelo = self.model.obtener_proveedores()
            
            if not proveedores_desde_modelo:
                self.proveedores = ['Proveedor A', 'Proveedor B']
                return False
                
            # Asegurar formato string
            if proveedores_desde_modelo and isinstance(proveedores_desde_modelo[0], dict):
                self.proveedores = [p.get('NombreProveedor', str(p)) for p in proveedores_desde_modelo]
            else:
                self.proveedores = proveedores_desde_modelo
            
            return True
            
        except Exception as e:
            print(f"❌ Error actualizando proveedores: {e}")
            self.proveedores = ['Proveedor A', 'Proveedor B']
            return False