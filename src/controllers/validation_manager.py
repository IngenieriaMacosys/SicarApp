# src/controllers/validation_manager.py
from typing import List, Dict, Any

class ValidationManager:
    """Manejador especializado para validaciones de datos"""
    
    def validar_datos_guardado(self, datos_formulario: Dict[str, str], datos_tabla: List[List]) -> Dict[str, Any]:
        """Valida que todos los datos necesarios estén presentes para guardar"""
        errores = []
        
        # Validar formulario
        if not datos_formulario.get('requisitor', '').strip():
            errores.append("El campo 'Requisitor' es obligatorio")
        
        if not datos_formulario.get('oc', '').strip():
            errores.append("El campo '#OC' es obligatorio")
        
        if not datos_formulario.get('vendedor', '').strip():
            errores.append("El campo 'Vendedor' es obligatorio")
        
        # Validar tabla
        if not datos_tabla:
            errores.append("No hay datos en la tabla para guardar")
        else:
            for i, fila in enumerate(datos_tabla, 1):
                if not fila[0].strip():  # Descripción vacía
                    errores.append(f"La descripción del producto {i} no puede estar vacía")
        
        if errores:
            return {'valido': False, 'errores': errores}
        
        return {'valido': True, 'errores': []}
    
    def validar_numero_ticket(self, numero_ticket: str) -> Dict[str, Any]:
        """Valida que el número de ticket sea válido"""
        if not numero_ticket or not numero_ticket.strip():
            return {'valido': False, 'error': 'Por favor, ingresa un número de ticket'}
        
        try:
            num_ticket = int(numero_ticket)
            if num_ticket <= 0:
                return {'valido': False, 'error': 'El número de ticket debe ser mayor a 0'}
            
            return {'valido': True, 'numero_ticket': num_ticket}
        except ValueError:
            return {'valido': False, 'error': 'El número de ticket debe ser un valor numérico'}