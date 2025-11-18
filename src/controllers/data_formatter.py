# src/controllers/data_formatter.py
from typing import List, Dict, Any
from decimal import Decimal

class DataFormatter:
    """Manejador especializado para formatear datos para la UI"""
    
    def __init__(self, financial_calculator):
        self.financial_calculator = financial_calculator
    
    def formatear_productos_para_tabla(self, productos: List[Dict]) -> List[List]:
        """Formatea los productos para ser mostrados en la tabla"""
        productos_formateados = []
        
        print(f"🔍 DataFormatter: Recibidos {len(productos)} productos para formatear")
        
        if not productos or not isinstance(productos, list):
            print(f"❌ ERROR: productos no es una lista válida: {type(productos)}")
            return []
        
        print(f"   🔍 Iniciando procesamiento de {len(productos)} productos...")
        
        for i, producto in enumerate(productos):
            try:
                if not producto or not isinstance(producto, dict):
                    print(f"❌ Producto {i} no es un diccionario válido: {type(producto)}")
                    continue
                    
                descripcion = producto.get('DescripcionProducto', '')
                print(f"   📦 Procesando producto {i}: '{descripcion}'")
                
                # Usar los campos reales de tu base de datos
                producto_formateado = [
                    descripcion,
                    f"{producto.get('Cantidad', 0):.2f}" if producto.get('Cantidad') else "0.00",
                    self.financial_calculator._formatear_moneda(producto.get('PrecioVenta')) if producto.get('PrecioVenta') else "$0.00",
                    "",  # Precio Adquisición
                    "",  # Proveedor
                    "",  # # Pedido Sicar
                    "",  # Clave SAT
                    "",  # Fecha Recibida
                    ""   # Forma Pago
                ]
                
                productos_formateados.append(producto_formateado)
                print(f"   ✅ Producto {i} AGREGADO a productos_formateados")
                
            except Exception as e:
                print(f"❌ Error procesando producto {i}: {e}")
                producto_formateado = [
                    f"Error en producto {i}",
                    "0.00",
                    "$0.00",
                    "", "", "", "", "", ""
                ]
                productos_formateados.append(producto_formateado)
                print(f"   ⚠️ Producto {i} agregado con valores por defecto debido a error")
    
        print(f"✅ DataFormatter COMPLETADO: {len(productos_formateados)} productos formateados")
        
        print(f"   🎯 Lista final de productos formateados:")
        for i, prod in enumerate(productos_formateados):
            print(f"      {i}: '{prod[0]}'")
        
        return productos_formateados
    
    def generar_resumen_guardado(self, ticket_actual: int, datos_formulario: Dict[str, str], 
                               calculos: Dict[str, Any], num_productos: int) -> str:
        """Genera un resumen legible de los datos a guardar"""
        return f"""
📋 RESUMEN DE GUARDADO:

🎫 Ticket: {ticket_actual}
👤 Cliente: {datos_formulario.get('cliente', '')}
👨‍💼 Requisitor: {datos_formulario.get('requisitor', '')}
📅 Fecha: {datos_formulario.get('fecha_recepcion', '')}
📄 #OC: {datos_formulario.get('oc', '')}
👨‍💼 Vendedor: {datos_formulario.get('vendedor', '')}

💰 RESUMEN FINANCIERO (IVA {calculos.get('porcentaje_iva', '16%')}):
   • Subtotal: {calculos.get('subtotal', '$0.00')}
   • IVA: {calculos.get('iva', '$0.00')}
   • Total: {calculos.get('total', '$0.00')}
   • Utilidad: {calculos.get('utilidad', '$0.00')}
   • Margen: {calculos.get('margen', '0.00%')}

📊 PRODUCTOS: {num_productos} productos en la tabla
"""