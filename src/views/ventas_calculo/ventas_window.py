import tkinter as tk
from tkinter import ttk, messagebox
from src.views.base.base_window import BaseWindow
from src.models.sicar_model import SicarModel
from src.controllers.sicar_controller import SicarController
from src.views.styles import Styles
# ✅ CORRECCIÓN: Importación directa para evitar problemas de caché
from src.views.components.editable_table import EditableTable
from src.views.components.header_frame import HeaderFrame
from src.views.components.search_frame import SearchFrame
from src.views.components.calculations_frame import CalculationsFrame
from src.views.components.buttons_frame import ButtonsFrame

class VentasWindow(BaseWindow):
    def __init__(self, root):
        # Inicializar dependencias específicas de ventas
        self.model = SicarModel()
        self.controller = SicarController(self.model)
        self.styles = Styles()
        self.proveedores = []
        self.tabla = None
        self.components = {}
    
        # Llamar al constructor de BaseWindow
        super().__init__(root, "Búsqueda por Ticket", "1400x600")
    
    def build_ui(self):
        """Construye la interfaz - VERSIÓN MEJORADA"""
        self.log_info("Iniciando construcción de UI...")
        
        # Configuración básica
        self.setup_root_grid()
        self.initialize_ventas_variables()
        
        # Cargar proveedores
        self.actualizar_proveedores()
        
        # Crear componentes
        self.create_components()
        
        self.log_info("Interfaz construida exitosamente")
    
    def setup_root_grid(self):
        """Configura grid con alturas mínimas"""
        self.root.columnconfigure(0, weight=1)  # ✅ ESTA LÍNEA ES CLAVE
        self.root.rowconfigure(0, weight=0)   # Search
        self.root.rowconfigure(1, weight=0)   # Header  
        self.root.rowconfigure(2, weight=1)   # Table
        self.root.rowconfigure(3, weight=0)   # Cálculos + Botones
    
    def initialize_ventas_variables(self):
        """Inicializa variables específicas de ventas"""
        self.cliente_text = tk.StringVar(value="")
        self.fecha_text = tk.StringVar(value="")
        self.requisitor_text = tk.StringVar(value="")
        self.oc_text = tk.StringVar(value="")
        self.vendedor_text = tk.StringVar(value="")
        
        self.subtotal_text = tk.StringVar(value="$0.00")
        self.iva_text = tk.StringVar(value="$0.00")
        self.total_text = tk.StringVar(value="$0.00")
        self.utilidad_text = tk.StringVar(value="$0.00")
        self.margen_text = tk.StringVar(value="0.00%")
        self.iva_seleccionado = tk.StringVar(value="8%")
    
    def actualizar_proveedores(self):
        """Actualiza la lista de proveedores"""
        try:
            proveedores_desde_modelo = self.model.obtener_proveedores()
            if proveedores_desde_modelo and isinstance(proveedores_desde_modelo[0], dict):
                self.proveedores = [p.get('NombreProveedor', str(p)) for p in proveedores_desde_modelo]
            else:
                self.proveedores = proveedores_desde_modelo or ['Proveedor A', 'Proveedor B']
            self.log_info(f"✅ {len(self.proveedores)} proveedores cargados")
        except Exception as e:
            self.log_error(f"Error cargando proveedores: {e}")
            self.proveedores = ['Proveedor A', 'Proveedor B']
    
    def create_components(self):
        """Crea todos los componentes - CORREGIDO"""
        # Search Frame - COLOCAR EN GRID PRINCIPAL
        search_component = SearchFrame(self.root, self, self.buscar_ticket)
        search_component.frame.grid(row=0, column=0, sticky='ew', padx=20, pady=5)  # ✅ AÑADIR
        self.components['search'] = search_component

        # Header Frame - COLOCAR EN GRID PRINCIPAL  
        header_component = HeaderFrame(self.root, self)
        header_component.frame.grid(row=1, column=0, sticky='ew', padx=20, pady=5)  # ✅ AÑADIR
        self.components['header'] = header_component

        # Table
        self.setup_table()

        # Cálculos y Botones
        self.create_bottom_row()
    def setup_table(self):
        """Configura la tabla de productos - VERSIÓN CON GUARDADO AUTOMÁTICO"""
        try:
            tabla_frame = ttk.LabelFrame(self.root, text="Detalle de Productos", padding="5")
            tabla_frame.grid(row=2, column=0, sticky='nsew', padx=20, pady=5)
            tabla_frame.columnconfigure(0, weight=1)
            tabla_frame.rowconfigure(0, weight=1)
        
            # Contenedor con scrollbar
            table_container = ttk.Frame(tabla_frame)
            table_container.grid(row=0, column=0, sticky='nsew')
            table_container.columnconfigure(0, weight=1)
            table_container.rowconfigure(0, weight=1)
        
            # Canvas y scrollbar
            canvas = tk.Canvas(table_container, bg='white')
            scrollbar = ttk.Scrollbar(table_container, orient="vertical", command=canvas.yview)
            scrollable_frame = ttk.Frame(canvas)
        
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", tags="frame")
            canvas.bind("<Configure>", lambda e: canvas.itemconfig("frame", width=e.width))
            canvas.configure(yscrollcommand=scrollbar.set)
        
            canvas.grid(row=0, column=0, sticky="nsew")
            scrollbar.grid(row=0, column=1, sticky="ns")
        
            # Headers y tabla
            headers = [
                'Descripción Producto', 'Cantidad', 'Precio Venta', 
                'Precio Adquisición', 'Proveedor', '# Pedido Sicar', 
                'Clave SAT', 'Fecha Recibida', 'Forma Pago'
            ]
        
            for col in range(len(headers)):
                scrollable_frame.columnconfigure(col, weight=1)
        
            # ✅ CORRECCIÓN: Pasar el proveedores_manager del modelo
            proveedores_manager = self.model.proveedores_manager
        
            # ✅ DEBUG DETALLADO
            print(f"🔍 VentasWindow - Manager disponible: {proveedores_manager is not None}")
            print(f"📋 VentasWindow - Manager tipo: {type(proveedores_manager)}")
            if proveedores_manager:
                print(f"📊 VentasWindow - Manager tiene {len(proveedores_manager.proveedores)} proveedores")
        
            self.tabla = EditableTable(
                scrollable_frame, 
                headers, 
                [3, 4, 5, 6, 7, 8],  # editable_columns
                self.on_tabla_edit,
                self.proveedores,
                proveedores_manager  # ✅ Ahora sí pasamos el manager
            )
        
            print(f"✅ Tabla creada con manager: {proveedores_manager is not None}")
        
        except Exception as e:
            self.log_error(f"Error configurando tabla: {e}")

    def create_bottom_row(self):
        """Crea fila inferior con cálculos y botones"""
        bottom_frame = ttk.Frame(self.root)
        bottom_frame.grid(row=3, column=0, sticky='ew', padx=20, pady=10)
        bottom_frame.columnconfigure(0, weight=1)
        bottom_frame.columnconfigure(1, weight=0)
        
        # Cálculos
        calculations_component = CalculationsFrame(bottom_frame, self, self.on_iva_change)
        calculations_component.frame.grid(row=0, column=0, sticky='w')
        self.components['calculations'] = calculations_component
        
        # Botones
        buttons_component = ButtonsFrame(bottom_frame, self.guardar_datos, self.limpiar_busqueda, self.root.quit)
        buttons_component.frame.grid(row=0, column=1, sticky='e')
        self.components['buttons'] = buttons_component
    
    # ===== MÉTODOS DE BÚSQUEDA MEJORADOS =====
    
    def buscar_ticket(self):
        """Busca un ticket en la base de datos - VERSIÓN REAL"""
        try:
            numero_ticket = self.components['search'].get_ticket_number()
            
            if not numero_ticket:
                messagebox.showwarning("Advertencia", "Por favor, ingresa un número de ticket")
                return
            
            if not numero_ticket.isdigit():
                messagebox.showwarning("Advertencia", "El número de ticket debe contener solo dígitos")
                return
            
            # Mostrar estado de búsqueda
            self.components['search'].set_searching_state(True)
            
            # Buscar ticket usando el controller
            resultado = self.controller.buscar_ticket(numero_ticket)
            
            if resultado.get('success'):
                # Actualizar UI con los datos del ticket
                self.actualizar_datos_ticket(resultado)
                messagebox.showinfo("Éxito", f"Ticket {numero_ticket} encontrado")
            else:
                error_msg = resultado.get('error', 'Error desconocido')
                messagebox.showerror("Error", f"No se pudo encontrar el ticket: {error_msg}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en búsqueda: {str(e)}")
        finally:
            # Restaurar estado normal
            self.components['search'].set_searching_state(False)
    
    def limpiar_busqueda(self):
        """Limpia toda la búsqueda y datos"""
        try:
            # Preguntar confirmación
            respuesta = messagebox.askyesno(
                "Confirmar limpieza", 
                "¿Estás seguro de que quieres limpiar todos los datos?\nSe perderán los cambios no guardados."
            )
            
            if respuesta:
                self.limpiar_datos()
                self.components['search'].clear_ticket_entry()
                messagebox.showinfo("Limpieza", "Todos los datos han sido limpiados")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error limpiando datos: {str(e)}")
    
    def limpiar_datos(self):
        """Limpia todos los datos de la UI"""
        self.cliente_text.set("")
        self.fecha_text.set("")
        self.requisitor_text.set("")
        self.oc_text.set("")
        self.vendedor_text.set("")
        
        # Resetear cálculos
        self.subtotal_text.set("$0.00")
        self.iva_text.set("$0.00")
        self.total_text.set("$0.00")
        self.utilidad_text.set("$0.00")
        self.margen_text.set("0.00%")
        self.iva_seleccionado.set("8%")
        
        # Limpiar tabla
        if self.tabla:
            self.tabla.clear()
        
        # Limpiar estado del controller
        if hasattr(self.controller, 'limpiar_estado'):
            self.controller.limpiar_estado()
    
    # ===== MÉTODOS DE EVENTOS =====
    
    def on_tabla_edit(self, event=None):
        """Maneja ediciones de la tabla"""
        self.recalcular()
        # Marcar datos como modificados
        if hasattr(self.controller, 'marcar_datos_modificados'):
            self.controller.marcar_datos_modificados()
    
    def on_iva_change(self, event=None):
        """Maneja cambio de IVA"""
        try:
            iva_seleccionado = self.iva_seleccionado.get()
            porcentaje_iva = float(iva_seleccionado.replace('%', '').strip())
            success = self.controller.actualizar_porcentaje_iva(porcentaje_iva)
            
            if success:
                self.recalcular()
                self.log_info(f"IVA actualizado a {porcentaje_iva}%")
            else:
                messagebox.showerror("Error", "No se pudo actualizar el IVA")
                
        except ValueError:
            messagebox.showerror("Error", "Valor de IVA inválido")
        except Exception as e:
            messagebox.showerror("Error", f"Error cambiando IVA: {str(e)}")
    
    def recalcular(self):
        """Recalcula valores financieros - VERSIÓN MEJORADA"""
        try:
            if self.tabla:
                datos_tabla = self.tabla.get_data()
                if datos_tabla:
                    calculos = self.controller.calcular_finanzas(datos_tabla)
                    self.subtotal_text.set(calculos['subtotal'])
                    self.iva_text.set(calculos['iva'])
                    self.total_text.set(calculos['total'])
                    self.utilidad_text.set(calculos['utilidad'])
                    self.margen_text.set(calculos['margen'])
                else:
                    # Si no hay datos, resetear cálculos
                    self.subtotal_text.set("$0.00")
                    self.iva_text.set("$0.00")
                    self.total_text.set("$0.00")
                    self.utilidad_text.set("$0.00")
                    self.margen_text.set("0.00%")
        except Exception as e:
            self.log_error(f"Error recalculando: {e}")
            messagebox.showerror("Error", f"Error en cálculos: {str(e)}")
    
    # ===== MÉTODOS DE GUARDADO MEJORADOS =====
    
    def guardar_datos(self):
        """Guarda los datos en la base de datos destino - VERSIÓN REAL"""
        try:
            # Verificar que hay un ticket cargado
            if not self.controller.estado.get('ticket_actual'):
                messagebox.showwarning("Advertencia", "No hay un ticket cargado para guardar")
                return False
            
            if not self.tabla:
                messagebox.showwarning("Advertencia", "No hay datos para guardar")
                return False
            
            # Obtener datos actuales
            datos_tabla = self.tabla.get_data()
            if not datos_tabla:
                messagebox.showwarning("Advertencia", "No hay productos en la tabla para guardar")
                return False
            
            # Preparar datos del formulario
            datos_formulario = {
                'cliente': self.cliente_text.get(),
                'fecha_recepcion': self.fecha_text.get(),
                'requisitor': self.requisitor_text.get().strip(),
                'oc': self.oc_text.get().strip(),
                'vendedor': self.vendedor_text.get().strip()
            }
            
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
                messagebox.showwarning("Campos obligatorios", mensaje_error)
                return False
            
            # Preparar datos completos para guardar
            calculos_actuales = {
                'subtotal': self.subtotal_text.get(),
                'iva': self.iva_text.get(),
                'total': self.total_text.get(),
                'utilidad': self.utilidad_text.get(),
                'margen': self.margen_text.get(),
                'porcentaje_iva': self.iva_seleccionado.get(),
                'valores_numericos': self.controller.calcular_finanzas(datos_tabla).get('valores_numericos', {})
            }
            
            datos_venta = {
                'ticket': self.controller.estado.get('ticket_actual'),
                'formulario': datos_formulario,
                'productos': datos_tabla,
                'calculos': calculos_actuales
            }
            
            # Mostrar confirmación
            respuesta = messagebox.askyesno(
                "Confirmar guardado",
                f"¿Estás seguro de que quieres guardar los datos?\n\n"
                f"Ticket: {datos_venta['ticket']}\n"
                f"Productos: {len(datos_tabla)}\n"
                f"Total: {calculos_actuales['total']}"
            )
            
            if not respuesta:
                return False
            
            # Llamar al controller para guardar
            resultado = self.controller.guardar_venta(datos_venta)
            
            if resultado.get('exito'):
                messagebox.showinfo("Éxito", "✅ Datos guardados exitosamente en la base de datos!")
                return True
            else:
                error_msg = resultado.get('error', 'Error desconocido al guardar')
                messagebox.showerror("Error", f"❌ Error al guardar: {error_msg}")
                return False
            
        except Exception as e:
            error_msg = f"Error inesperado al guardar: {str(e)}"
            messagebox.showerror("Error", error_msg)
            return False
    
    def actualizar_datos_ticket(self, resultado):
        """Actualiza datos del ticket - VERSIÓN MEJORADA"""
        try:
            ticket_info = resultado['ticket_info']
            productos = resultado['productos']
            
            # Actualizar campos del formulario
            self.cliente_text.set(ticket_info.get('cliente', ''))
            self.fecha_text.set(ticket_info.get('fecha_recepcion', ''))
            
            # Limpiar campos editables (para nueva entrada)
            self.requisitor_text.set("")
            self.oc_text.set("")
            self.vendedor_text.set("")
            
            # Cargar productos en tabla
            if self.tabla and productos:
                self.tabla.clear()
                for producto in productos:
                    self.tabla.add_row(producto)
            
            # Recalcular
            self.recalcular()
            
            self.log_info(f"Datos del ticket {self.controller.estado.get('ticket_actual')} cargados")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error actualizando datos: {str(e)}")
    
    def cleanup(self):
        """Limpieza"""
        if self.tabla:
            self.tabla.clear()