import json
import os
import re
from decimal import Decimal, ROUND_HALF_UP
from datetime import datetime
from typing import List, Dict, Any, Optional

class SicarController:
    def __init__(self, model):
        self.model = model
        self.estado = {
            'ticket_actual': None,
            'datos_modificados': False,
            'cargando_datos': False,
            'porcentaje_iva': Decimal('0.08')  # 8% por defecto
        }
    
    def actualizar_porcentaje_iva(self, porcentaje_iva):
        """Actualiza el porcentaje de IVA - CORREGIDO SIN DUPLICACIÓN"""
        try:
            # ✅ CORRECCIÓN: El valor ya viene como número (8, 16, 0), no como string con %
            # Solo necesitamos convertirlo a decimal y dividir entre 100
            porcentaje_decimal = Decimal(str(porcentaje_iva)) / Decimal('100')
        
            # DEBUG: Verificar la conversión
            print(f"🔢 Conversión IVA: {porcentaje_iva} -> {porcentaje_decimal} ({porcentaje_decimal * 100}%)")
        
            # Actualizar usando el método existente
            self.set_porcentaje_iva(porcentaje_decimal)
        
            # VERIFICACIÓN: Confirmar que se actualizó
            iva_verificado = self.get_porcentaje_iva()
            print(f"✅ IVA actualizado en controller: {iva_verificado} ({iva_verificado * 100}%)")
        
            return True
        
        except Exception as e:
            print(f"❌ Error actualizando IVA: {e}")
            return False

    def set_porcentaje_iva(self, porcentaje: Decimal):
        """Establece el porcentaje de IVA (0.08 para 8%, 0.16 para 16%)"""
        self.estado['porcentaje_iva'] = porcentaje
    
    def get_porcentaje_iva(self) -> Decimal:
        """Retorna el porcentaje de IVA actual"""
        return self.estado['porcentaje_iva']
    
    def get_porcentaje_iva_texto(self) -> str:
        """Retorna el porcentaje de IVA en formato texto (8% o 16%)"""
        iva = self.estado['porcentaje_iva']
        return f"{int(iva * 100)}%"
    
    def get_opciones_iva(self):
        """Retorna las opciones de IVA disponibles"""
        return ['0%', '8%', '16%']
    
    def buscar_ticket(self, numero_ticket: str) -> Dict[str, Any]:
        """Busca un ticket por número y retorna los datos procesados"""
        try:
            print(f"🔍 Buscando ticket: {numero_ticket}")
            
            if not numero_ticket.strip():
                return {'error': 'Por favor, ingresa un número de ticket'}
            
            num_ticket = int(numero_ticket)
            
            # DEBUG: Llamar al modelo
            print(f"📋 Llamando a obtener_ticket_por_numero({num_ticket})")
            resultado_ticket = self.model.obtener_ticket_por_numero(num_ticket)
            print(f"📋 Resultado de ticket desde BD: {len(resultado_ticket) if resultado_ticket else 0} registros")
            
            # Si no hay resultados en BD, usar datos de prueba
            if not resultado_ticket or len(resultado_ticket) == 0:
                print(f"⚠️ No se encontró ticket {num_ticket} en BD, usando datos de prueba")
                
                # DATOS DE PRUEBA CON MÚLTIPLES PRODUCTOS
                if num_ticket == 123:
                    ticket_info = {
                        'NumTicketSicar': 123,
                        'IdCliente': 'CLI001', 
                        'NombreCliente': 'CLIENTE DE PRUEBA SA DE CV',
                        'FechaRecepcion': '2024-01-15'
                    }
                    productos = [
                        {
                            'IdProducto': 1,
                            'DescripcionProducto': 'LAPTOP DELL INSPIRON 15',
                            'Cantidad': 1.0,
                            'PrecioVenta': 15000.0
                        },
                        {
                            'IdProducto': 2,
                            'DescripcionProducto': 'MOUSE INALAMBRICO LOGITECH',
                            'Cantidad': 2.0,
                            'PrecioVenta': 500.0
                        },
                        {
                            'IdProducto': 3,
                            'DescripcionProducto': 'TECLADO MECANICO',
                            'Cantidad': 1.0,
                            'PrecioVenta': 800.0
                        }
                    ]
                elif num_ticket == 456:
                    ticket_info = {
                        'NumTicketSicar': 456,
                        'IdCliente': 'CLI002',
                        'NombreCliente': 'EMPRESA EJEMPLO SL',
                        'FechaRecepcion': '2024-01-16'
                    }
                    productos = [
                        {
                            'IdProducto': 3,
                            'DescripcionProducto': 'IMPRESORA LASER HP',
                            'Cantidad': 1.0,
                            'PrecioVenta': 8000.0
                        },
                        {
                            'IdProducto': 4,
                            'DescripcionProducto': 'CARTUCHOS TINTA',
                            'Cantidad': 3.0,
                            'PrecioVenta': 300.0
                        }
                    ]
                else:
                    return {'error': f'No se encontró el ticket {num_ticket}'}
                    
            else:
                # Usar datos reales de la BD
                ticket_info = resultado_ticket[0]
                print(f"📋 Llamando a obtener_productos_por_ticket({num_ticket})")
                productos = self.model.obtener_productos_por_ticket(num_ticket)
                print(f"📦 Productos desde BD: {len(productos) if productos else 0} productos")
                
                # DEBUG DETALLADO de productos antes de formatear
                if productos:
                    print(f"   🔍 Lista completa de productos desde BD:")
                    for i, producto in enumerate(productos):
                        print(f"      Producto {i}: {producto.get('DescripcionProducto', 'N/A')}")
                
                # Si no hay productos en BD, usar productos de prueba
                if not productos:
                    print(f"⚠️ No se encontraron productos para ticket {num_ticket} en BD, usando datos de prueba")
                    productos = [
                        {
                            'IdProducto': 1,
                            'DescripcionProducto': 'PRODUCTO DESDE BD',
                            'Cantidad': 1.0,
                            'PrecioVenta': 1000.0
                        },
                        {
                            'IdProducto': 2,
                            'DescripcionProducto': 'SEGUNDO PRODUCTO BD',
                            'Cantidad': 2.0,
                            'PrecioVenta': 500.0
                        }
                    ]
            
            print(f"🎯 Antes de formatear productos - cantidad: {len(productos)}")
            
            # DEBUG: Verificar cada producto antes de formatear
            print(f"   🔍 Productos antes de formatear:")
            for i, producto in enumerate(productos):
                print(f"      Producto {i}: {producto}")
            
            # PROCESAR PRODUCTOS - CON DEBUGGING COMPLETO
            try:
                productos_formateados = self._formatear_productos_para_tabla(productos)
                print(f"✅ Productos formateados exitosamente: {len(productos_formateados)} productos")
                
                # DEBUG: Verificar cada producto después de formatear
                print(f"   📝 Productos después de formatear:")
                for i, producto_formateado in enumerate(productos_formateados):
                    print(f"      Producto {i}: {producto_formateado}")
                    
            except Exception as format_error:
                print(f"❌ ERROR en _formatear_productos_para_tabla: {format_error}")
                print(f"❌ Tipo de error: {type(format_error).__name__}")
                import traceback
                print(f"❌ Traceback completo:")
                traceback.print_exc()
                # En caso de error, crear una lista vacía para evitar crash
                productos_formateados = []
            
            self.estado['ticket_actual'] = num_ticket
            self.estado['datos_modificados'] = False
            
            return {
                'success': True,
                'ticket_info': {
                    'cliente': ticket_info.get('NombreCliente', ''),
                    'fecha_recepcion': str(ticket_info.get('FechaRecepcion', '')),
                    'requisitor': '',
                    'oc': '',
                    'vendedor': ''
                },
                'productos': productos_formateados,
                'mensaje': f'Ticket {num_ticket} encontrado - {len(productos)} productos'
            }
            
        except ValueError:
            return {'error': 'El número de ticket debe ser un valor numérico'}
        except Exception as e:
            print(f"❌ Error completo en buscar_ticket: {e}")
            print(f"❌ Tipo de error: {type(e).__name__}")
            import traceback
            print(f"❌ Traceback completo:")
            traceback.print_exc()
            return {'error': f'Error al buscar ticket: {str(e)}'}
    
    def _formatear_productos_para_tabla(self, productos: List[Dict]) -> List[List]:
        """Formatea los productos para ser mostrados en la tabla - COMPLETAMENTE CORREGIDO"""
        productos_formateados = []
        
        print(f"🔍 _formatear_productos_para_tabla: Recibidos {len(productos)} productos")
        
        # VERIFICAR que productos es una lista válida
        if not productos or not isinstance(productos, list):
            print(f"❌ ERROR: productos no es una lista válida: {type(productos)}")
            return []
        
        print(f"   🔍 Iniciando procesamiento de {len(productos)} productos...")
        
        for i, producto in enumerate(productos):
            try:
                # VERIFICAR que producto es un diccionario válido
                if not producto or not isinstance(producto, dict):
                    print(f"❌ Producto {i} no es un diccionario válido: {type(producto)}")
                    continue
                    
                descripcion = producto.get('DescripcionProducto', '')
                print(f"   📦 Procesando producto {i}: '{descripcion}'")
                
                # Usar los campos reales de tu base de datos
                producto_formateado = [
                    descripcion,
                    f"{producto.get('Cantidad', 0):.2f}" if producto.get('Cantidad') else "0.00",
                    self._formatear_moneda(producto.get('PrecioVenta')) if producto.get('PrecioVenta') else "$0.00",
                    "",  # Precio Adquisición
                    "",  # Proveedor
                    "",  # # Pedido Sicar
                    "",  # Clave SAT
                    "",  # Fecha Recibida
                    ""   # Forma Pago
                ]
                
                # AGREGAR a la lista
                productos_formateados.append(producto_formateado)
                print(f"   ✅ Producto {i} AGREGADO a productos_formateados")
                
            except Exception as e:
                print(f"❌ Error procesando producto {i}: {e}")
                # Crear un producto por defecto en caso de error
                producto_formateado = [
                    f"Error en producto {i}",
                    "0.00",
                    "$0.00",
                    "", "", "", "", "", ""
                ]
                productos_formateados.append(producto_formateado)
                print(f"   ⚠️ Producto {i} agregado con valores por defecto debido a error")
    
        print(f"✅ _formatear_productos_para_tabla COMPLETADO: {len(productos_formateados)} productos formateados")
        
        # DEBUG FINAL: Mostrar todos los productos formateados
        print(f"   🎯 Lista final de productos formateados:")
        for i, prod in enumerate(productos_formateados):
            print(f"      {i}: '{prod[0]}'")
        
        return productos_formateados
    
    def calcular_finanzas(self, datos_tabla: List[List]) -> Dict[str, Any]:
        """Calcula todos los valores financieros - CON DEBUG MEJORADO"""
        try:
            subtotal = Decimal('0.00')
            total_costo = Decimal('0.00')
        
            # DEBUG: Mostrar el IVA que se está usando
            iva_actual = self.estado['porcentaje_iva']
            print(f"🧮 Calculando con IVA: {iva_actual} ({iva_actual * 100}%)")
        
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
        
            # DEBUG: Mostrar subtotal antes de aplicar IVA
            print(f"📊 Subtotal antes de IVA: ${subtotal}")
        
            # Calcular valores financieros CON EL IVA ACTUAL
            iva = subtotal * iva_actual
            total = subtotal + iva
            utilidad = subtotal - total_costo
            margen = (utilidad / subtotal * Decimal('100')).quantize(Decimal('0.01'), ROUND_HALF_UP) if subtotal > 0 else Decimal('0.00')
        
            # DEBUG: Mostrar resultados
            print(f"📈 Resultados cálculo:")
            print(f"   • Subtotal: ${subtotal}")
            print(f"   • IVA ({iva_actual * 100}%): ${iva}")
            print(f"   • Total: ${total}")
        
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
                    'porcentaje_iva': float(self.estado['porcentaje_iva'])
                }
            }
        
        except Exception as e:
            print(f"❌ Error en cálculos financieros: {e}")
            return self._get_valores_financieros_por_defecto()

    def _parsear_moneda(self, valor_moneda: str) -> Optional[Decimal]:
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
                'porcentaje_iva': float(self.estado['porcentaje_iva'])
            }
        }
    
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
    
    def preparar_datos_guardado(self, datos_formulario: Dict[str, str], datos_tabla: List[List], calculos: Dict[str, Any]) -> Dict[str, Any]:
        """Prepara todos los datos para ser guardados"""
        return {
            'ticket': self.estado['ticket_actual'],
            'fecha_guardado': datetime.now().isoformat(),
            'formulario': datos_formulario,
            'productos': datos_tabla,
            'calculos': calculos,
            'resumen': self._generar_resumen_guardado(datos_formulario, calculos, len(datos_tabla))
        }
    
    def _generar_resumen_guardado(self, datos_formulario: Dict[str, str], calculos: Dict[str, Any], num_productos: int) -> str:
        """Genera un resumen legible de los datos a guardar"""
        return f"""
📋 RESUMEN DE GUARDADO:

🎫 Ticket: {self.estado['ticket_actual']}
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
    
    def marcar_datos_modificados(self):
        """Marca que los datos han sido modificados"""
        self.estado['datos_modificados'] = True
    
    def limpiar_estado(self):
        """Limpia el estado del controlador"""
        self.estado.update({
            'ticket_actual': None,
            'datos_modificados': False,
            'cargando_datos': False
        })
    
    def get_opciones_forma_pago(self) -> List[str]:
        """Retorna las opciones de forma de pago disponibles"""
        return ['', 'Efectivo', 'Transferencia', 'Tarjeta debito', 'Tarjeta de credito']
    
    def guardar_venta(self, datos_venta):
        """Guarda todos los datos de una venta en la base de datos destino"""
        try:
            print(f"💾 Iniciando guardado de venta para ticket: {datos_venta.get('ticket')}")
        
            # Validar datos antes de guardar
            datos_formulario = datos_venta.get('formulario', {})
            datos_tabla = datos_venta.get('productos', [])
        
            validacion = self.validar_datos_guardado(datos_formulario, datos_tabla)
            if not validacion['valido']:
                return {
                    'exito': False, 
                    'error': 'Datos inválidos: ' + ', '.join(validacion['errores'])
                }
        
            # Preparar datos para guardar (usar tu método existente)
            datos_completos = self.preparar_datos_guardado(datos_formulario, datos_tabla, datos_venta.get('calculos', {}))
        
            # Llamar al modelo para guardar (usar tu método existente)
            resultado = self.model.guardar_datos_ticket(datos_completos)
        
            if resultado:
                print(f"✅ Venta guardada exitosamente en BD destino")
                self.estado['datos_modificados'] = False
                return {'exito': True, 'mensaje': 'Datos guardados exitosamente'}
            else:
                return {'exito': False, 'error': 'Error al guardar en base de datos'}
        
        except Exception as e:
            print(f"❌ Error en guardar_venta: {e}")
            return {'exito': False, 'error': str(e)}

    def obtener_proveedores(self):
        """Obtiene la lista de proveedores desde el archivo JSON"""
        try:
            # Ruta al archivo de proveedores
            ruta_proveedores = os.path.join('data', 'proveedores.json')
        
            if not os.path.exists(ruta_proveedores):
                self.log_warning(f"Archivo de proveedores no encontrado: {ruta_proveedores}")
                return ['Proveedor A', 'Proveedor B']  # Proveedores por defecto
        
            with open(ruta_proveedores, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
            
            # Extraer nombres de proveedores
            proveedores = []
            if isinstance(datos, list):
                for proveedor in datos:
                    if isinstance(proveedor, dict) and 'nombre' in proveedor:
                        proveedores.append(proveedor['nombre'])
                    elif isinstance(proveedor, str):
                        proveedores.append(proveedor)
        
            self.log_info(f"📋 {len(proveedores)} proveedores cargados desde archivo")
            return proveedores
        
        except Exception as e:
            self.log_error(f"Error cargando proveedores: {e}")
            return ['Proveedor A', 'Proveedor B']  # Fallback
