# src/controllers/data_preparer.py
from datetime import datetime
from typing import List, Dict, Any

class DataPreparer:
    """Manejador especializado para preparar datos para la base de datos"""
    
    def preparar_datos_guardado(self, ticket_actual: int, datos_formulario: Dict[str, str], 
                              datos_tabla: List[List], calculos: Dict[str, Any]) -> Dict[str, Any]:
        """Prepara todos los datos para ser guardados en la base de datos"""
        return {
            'ticket': ticket_actual,
            'fecha_guardado': datetime.now().isoformat(),
            'formulario': datos_formulario,
            'productos': datos_tabla,
            'calculos': calculos
        }
    
    def extraer_proveedores_unicos(self, datos_tabla: List[List]) -> List[str]:
        """Extrae proveedores únicos de los datos de la tabla"""
        proveedores_unicos = set()
        
        for fila in datos_tabla:
            if len(fila) > 4 and fila[4]:  # Índice 4 es la columna de proveedor
                proveedor = fila[4].strip()
                if proveedor:
                    proveedores_unicos.add(proveedor)
        
        return list(proveedores_unicos)