from src.models.database import Database
from src.models.destination_database import DestinationDatabase
from src.models.proveedores_manager import ProveedoresManager

class SicarModel:
    def __init__(self):
        self.db = Database()
        self.dest_db = DestinationDatabase()
        self.proveedores_manager = ProveedoresManager()
    
    # ===== MÉTODOS DE CONSULTA (BASE DE DATOS ORIGEN) =====
    
    def obtener_todos_tickets(self):
        """Obtiene todos los tickets Sicar (desde BD origen)"""
        query = """
        SELECT 
            NumTicketSicar,
            IdCliente,
            NombreCliente,
            FechaRecepcion
        FROM InfoSicar 
        ORDER BY NumTicketSicar
        """
        return self.db.execute_query(query)
    
    def obtener_todos_clientes(self):
        """Obtiene todos los clientes únicos (desde BD origen)"""
        query = """
        SELECT DISTINCT 
            IdCliente,
            NombreCliente
        FROM InfoSicar 
        ORDER BY NombreCliente
        """
        return self.db.execute_query(query)
    
    def obtener_ticket_por_numero(self, num_ticket):
        """Obtiene un ticket específico por número (desde BD origen)"""
        try:
            print(f"🔍 Buscando ticket {num_ticket} en la base de datos ORIGEN...")
            query = """
            SELECT 
                NumTicketSicar,
                IdCliente,
                NombreCliente,
                FechaRecepcion
            FROM InfoSicar 
            WHERE NumTicketSicar = %s
            """
            resultado = self.db.execute_query(query, (num_ticket,))
            print(f"📋 Resultado BD ORIGEN para ticket {num_ticket}: {resultado}")
            
            return resultado
            
        except Exception as e:
            print(f"❌ Error en obtener_ticket_por_numero: {e}")
            return []
    
    def obtener_productos_por_ticket(self, num_ticket):
        """Obtiene los productos de un ticket específico (desde BD origen)"""
        try:
            print(f"🔍 Buscando productos para ticket {num_ticket} en la base de datos ORIGEN...")
            query = """
            SELECT 
                IdProducto,
                DescripcionProducto,
                Cantidad,
                PrecioVenta
            FROM TicketProductos 
            WHERE NumTicketSicar = %s
            ORDER BY IdRegistro
            """
            resultado = self.db.execute_query(query, (num_ticket,))
            print(f"📦 Resultado BD ORIGEN productos para ticket {num_ticket}: {resultado}")
            
            return resultado
            
        except Exception as e:
            print(f"❌ Error en obtener_productos_por_ticket: {e}")
            return []
    
    # ===== MÉTODOS DE PROVEEDORES =====
    
    def obtener_proveedores(self):
        """Retorna todos los proveedores para el dropdown"""
        return self.proveedores_manager.obtener_proveedores()
    
    def guardar_proveedor(self, nombre_proveedor):
        """Guarda un proveedor en el archivo JSON"""
        return self.proveedores_manager.agregar_proveedor(nombre_proveedor)
    
    def procesar_proveedores_desde_datos(self, datos_tabla):
        """Procesa y guarda proveedores desde los datos de la tabla - CORREGIDO"""
        proveedores_unicos = set()
        
        for fila in datos_tabla:
            if len(fila) > 4 and fila[4]:  # Índice 4 es la columna de proveedor
                proveedor = fila[4].strip()
                if proveedor:
                    proveedores_unicos.add(proveedor)
        
        if proveedores_unicos:
            # Usar el método correcto que SÍ existe en ProveedoresManager
            return self.proveedores_manager.agregar_proveedores_lote(list(proveedores_unicos))
        return 0
    
    # ===== MÉTODOS DE GUARDADO (BASE DE DATOS DESTINO) =====
    
    def guardar_datos_ticket(self, datos_completos):
        """Guarda todos los datos del ticket en la base de datos DESTINO"""
        try:
            # Iniciar transacción en la base de datos DESTINO
            if self.dest_db.connection:
                self.dest_db.connection.start_transaction()
            
            # 1. Guardar en tabla 'compra' (en BD destino)
            id_compra = self.guardar_compra(datos_completos)
            
            # 2. Guardar en tabla 'calculotransaccion' (en BD destino)
            self.guardar_calculo_transaccion(id_compra, datos_completos)
            
            # 3. Guardar en tabla 'detallecompra' (en BD destino)
            self.guardar_detalle_compra(id_compra, datos_completos)
            
            # Confirmar transacción en BD destino
            if self.dest_db.connection:
                self.dest_db.connection.commit()
            
            print(f"✅ Datos guardados exitosamente en BD DESTINO. ID Compra: {id_compra}")
            return True
            
        except Exception as e:
            # Revertir transacción en caso de error
            if self.dest_db.connection:
                self.dest_db.connection.rollback()
            print(f"❌ Error guardando en BD DESTINO: {e}")
            return False

    def guardar_compra(self, datos_completos):
        """Guarda los datos principales en la tabla 'compra' de la BD destino"""
        try:
            formulario = datos_completos['formulario']
            calculos = datos_completos['calculos']['valores_numericos']
            
            # Obtener el próximo ID auto-incremental desde BD destino
            query_id = "SELECT COALESCE(MAX(IdCompra), 0) + 1 AS next_id FROM compra"
            resultado = self.dest_db.execute_query(query_id)
            id_compra = resultado[0]['next_id'] if resultado else 1
            
            # Insertar en tabla compra de BD destino
            query = """
            INSERT INTO compra (
                IdCompra, IdTicketSicar, IdCliente, NombreCliente, 
                Requisitor, Fecha, NumOrdenCompra, DescripcionCompra, 
                IdVendedor, Vendedor
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            valores = (
                id_compra,
                datos_completos['ticket'],
                1,  # IdCliente - temporal
                formulario['cliente'],
                formulario['requisitor'],
                formulario['fecha_recepcion'],
                formulario['oc'],
                f"Compra del ticket {datos_completos['ticket']}",
                1,  # IdVendedor - temporal
                formulario['vendedor']
            )
            
            self.dest_db.execute_query(query, valores)
            print(f"✅ Compra guardada en BD DESTINO con ID: {id_compra}")
            return id_compra
            
        except Exception as e:
            print(f"❌ Error guardando compra en BD DESTINO: {e}")
            raise

    def guardar_calculo_transaccion(self, id_compra, datos_completos):
        """Guarda los cálculos en la tabla 'calculotransaccion' de la BD destino"""
        try:
            calculos = datos_completos['calculos']['valores_numericos']
            
            # Obtener el próximo ID auto-incremental desde BD destino
            query_id = "SELECT COALESCE(MAX(IdCalculo), 0) + 1 AS next_id FROM calculotransaccion"
            resultado = self.dest_db.execute_query(query_id)
            id_calculo = resultado[0]['next_id'] if resultado else 1
            
            query = """
            INSERT INTO calculotransaccion (
                IdCalculo, IdCompra, Subtotal, Iva, Total, 
                Utilidad, MargenUtilidad
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
            """
            
            valores = (
                id_calculo,
                id_compra,
                calculos['subtotal'],
                calculos['iva'],
                calculos['total'],
                calculos['utilidad'],
                calculos['margen']
            )
            
            self.dest_db.execute_query(query, valores)
            print(f"✅ Cálculos guardados en BD DESTINO para compra: {id_compra}")
            
        except Exception as e:
            print(f"❌ Error guardando cálculos en BD DESTINO: {e}")
            raise

    def guardar_detalle_compra(self, id_compra, datos_completos):
        """Guarda los detalles de productos en 'detallecompra' de la BD destino"""
        try:
            productos = datos_completos['productos']
            
            for i, producto in enumerate(productos, 1):
                # Obtener el próximo ID auto-incremental desde BD destino
                query_id = "SELECT COALESCE(MAX(IdDetalleCompra), 0) + 1 AS next_id FROM detallecompra"
                resultado = self.dest_db.execute_query(query_id)
                id_detalle = resultado[0]['next_id'] if resultado else 1
                
                query = """
                INSERT INTO detallecompra (
                    IdDetalleCompra, IdCompra, IdProducto, NombreProducto,
                    DescripcionProducto, Cantidad, PrecioVenta, PrecioAdquisicion,
                    NumPedidoSicar, ClaveSat, FechaRecibo, FormaPago
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                
                # Parsear valores numéricos
                cantidad = self._parsear_numero(producto[1])
                precio_venta = self._parsear_moneda(producto[2])
                precio_adquisicion = self._parsear_moneda(producto[3])
                
                valores = (
                    id_detalle,
                    id_compra,
                    i,
                    producto[0],
                    producto[0],
                    cantidad,
                    precio_venta,
                    precio_adquisicion,
                    self._parsear_entero(producto[5]),
                    producto[6],
                    producto[7] if producto[7] else None,
                    producto[8]
                )
                
                self.dest_db.execute_query(query, valores)
            
            print(f"✅ {len(productos)} productos guardados en BD DESTINO para compra: {id_compra}")
            
        except Exception as e:
            print(f"❌ Error guardando detalles en BD DESTINO: {e}")
            raise

    # ===== MÉTODOS AUXILIARES =====
    
    def _parsear_moneda(self, valor_moneda):
        """Convierte string de moneda a float"""
        if not valor_moneda:
            return 0.0
        try:
            valor_limpio = str(valor_moneda).replace('$', '').replace(',', '').strip()
            return float(valor_limpio) if valor_limpio else 0.0
        except ValueError:
            return 0.0

    def _parsear_numero(self, valor):
        """Convierte string a float"""
        if not valor:
            return 0.0
        try:
            return float(valor)
        except ValueError:
            return 0.0

    def _parsear_entero(self, valor):
        """Convierte string a int"""
        if not valor:
            return 0
        try:
            return int(valor)
        except ValueError:
            return 0