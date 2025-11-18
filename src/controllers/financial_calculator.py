# src/controllers/financial_calculator.py
import re
from decimal import Decimal, ROUND_HALF_UP
from typing import List, Dict, Any

class FinancialCalculator:
    """Manejador especializado para cálculos financieros"""
    
    def __init__(self, porcentaje_iva: Decimal = Decimal('0.16')):
        self.porcentaje_iva = porcentaje_iva
    
    def set_porcentaje_iva(self, porcentaje: Decimal):
        """Establece el porcentaje de IVA"""
        self.porcentaje_iva = porcentaje
    
    def get_porcentaje_iva_texto(self) -> str:
        """Retorna el porcentaje de IVA en formato texto"""
        return f"{int(self.porcentaje_iva * 100)}%"
    
    def calcular_finanzas(self, datos_tabla: List[List]) -> Dict[str, Any]:
        """Calcula todos los valores financieros basados en los datos de la tabla"""
        try:
            subtotal = Decimal('0.00')
            total_costo = Decimal('0.00')
            
            for fila in datos_tabla:
                # Calcular subtotal (Precio Venta)
                if fila[2]:  # Precio Venta
                    precio_venta = self._parsear_moneda(fila[2])
                    if precio_venta is not None:
                        subtotal += precio_venta
                
                # Calcular costo total (Precio Adquisición)
                if fila[3]:  # Precio Adquisición
                    precio_costo = self._parsear_moneda(fila[3])
                    if precio_costo is not None:
                        total_costo += precio_costo
            
            # Calcular valores financieros CON EL IVA SELECCIONADO
            iva = subtotal * self.porcentaje_iva
            total = subtotal + iva
            utilidad = subtotal - total_costo
            margen = (utilidad / subtotal * Decimal('100')).quantize(Decimal('0.01'), ROUND_HALF_UP) if subtotal > 0 else Decimal('0.00')
            
            return {
                'subtotal': self._formatear_moneda(subtotal),
                'iva': self._formatear_moneda(iva),
                'total': self._formatear_moneda(total),
                'utilidad': self._formatear_moneda(utilidad),
                'margen': f"{margen:.2f}%",
                'porcentaje_iva': self.get_porcentaje_iva_texto(),
                'valores_numericos': {
                    'subtotal': float(subtotal),
                    'iva': float(iva),
                    'total': float(total),
                    'utilidad': float(utilidad),
                    'margen': float(margen),
                    'porcentaje_iva': float(self.porcentaje_iva)
                }
            }
            
        except Exception as e:
            print(f"Error en cálculos financieros: {e}")
            return self._get_valores_financieros_por_defecto()
    
    def _parsear_moneda(self, valor_moneda: str) -> Decimal:
        """Convierte un string de moneda a Decimal"""
        if not valor_moneda:
            return None
        
        try:
            # Remover símbolos de moneda y comas
            valor_limpio = re.sub(r'[^\d.]', '', str(valor_moneda))
            if not valor_limpio:
                return None
            
            return Decimal(valor_limpio).quantize(Decimal('0.01'), ROUND_HALF_UP)
        except:
            return None
    
    def _formatear_moneda(self, valor) -> str:
        """Formatea un valor como moneda"""
        if valor is None:
            return ""
        
        try:
            if isinstance(valor, (int, float)):
                valor = Decimal(str(valor))
            elif isinstance(valor, str):
                valor = self._parsear_moneda(valor) or Decimal('0.00')
            
            return f"${valor:,.2f}"
        except:
            return "$0.00"
    
    def _get_valores_financieros_por_defecto(self) -> Dict[str, Any]:
        """Retorna valores por defecto para cálculos financieros"""
        return {
            'subtotal': "$0.00",
            'iva': "$0.00",
            'total': "$0.00",
            'utilidad': "$0.00",
            'margen': "0.00%",
            'porcentaje_iva': self.get_porcentaje_iva_texto(),
            'valores_numericos': {
                'subtotal': 0.0,
                'iva': 0.0,
                'total': 0.0,
                'utilidad': 0.0,
                'margen': 0.0,
                'porcentaje_iva': float(self.porcentaje_iva)
            }
        }