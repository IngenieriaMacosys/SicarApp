import tkinter as tk
from tkinter import ttk, messagebox
from src.models.sicar_model import SicarModel
from src.controllers.sicar_controller import SicarController
from src.views.styles import Styles
from src.views.components import (
    EditableTable, HeaderFrame, SearchFrame, 
    CalculationsFrame, ButtonsFrame
)

class VentasWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Sicar - Búsqueda por Ticket")
        # AUMENTAR LA ALTURA DE 800 a 900 para dar más espacio
        self.root.geometry("1400x900")
        
        # Inicializar modelo y controlador
        self.model = SicarModel()
        self.controller = SicarController(self.model)
        
        # Configurar estilos
        self.styles = Styles()
        
        # Inicializar variables
        self.initialize_variables()
        
        # Inicializar componentes
        self.components = {}
        
        # Lista de proveedores para el dropdown
        self.proveedores = []
        
        # Crear interfaz
        self.crear_interfaz()
    
    def initialize_variables(self):
        """Inicializa todas las variables de control"""
        # Variables para los datos
        self.cliente_text = tk.StringVar(value="")
        self.fecha_text = tk.StringVar(value="")
        self.requisitor_text = tk.StringVar(value="")
        self.oc_text = tk.StringVar(value="")
        self.vendedor_text = tk.StringVar(value="")
        
        # Variables para cálculos
        self.subtotal_text = tk.StringVar(value="$0.00")
        self.iva_text = tk.StringVar(value="$0.00")
        self.total_text = tk.StringVar(value="$0.00")
        self.utilidad_text = tk.StringVar(value="$0.00")
        self.margen_text = tk.StringVar(value="0.00%")
        
        # Variable para el selector de IVA
        self.iva_seleccionado = tk.StringVar(value="16%")

    def crear_interfaz(self):
        """Crea la interfaz principal"""
        # Configurar grid para todo el root
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=0)  # Search
        self.root.rowconfigure(1, weight=0)  # Header
        self.root.rowconfigure(2, weight=1)  # Table (CAMBIADO: weight=1 para que se expanda)
        self.root.rowconfigure(3, weight=0)  # Cálculos + Botones
        
        # Crear componentes
        self.create_components()
        
        # Configurar tabla
        self.setup_table()
        
        # Forzar que la ventana se redibuje
        self.root.update_idletasks()
        self.root.update()
        print("🔄 Interfaz completamente configurada")
        print(f"📏 Tamaño de la ventana: {self.root.winfo_width()}x{self.root.winfo_height()}")
        
        # VERIFICAR SUPERPOSICIÓN después de un delay
        self.root.after(200, self.check_overlap)

    def create_components(self):
        """Crea todos los componentes de la interfaz"""
        # Frame de búsqueda - Fila 0
        self.components['search'] = SearchFrame(
            self.root,
            self,
            self.buscar_ticket
        )
        self.components['search'].frame.grid(row=0, column=0, sticky='ew', padx=20, pady=(10, 5))
        
        # Frame de datos del ticket - Fila 1
        self.components['header'] = HeaderFrame(
            self.root, 
            self
        )
        self.components['header'].frame.grid(row=1, column=0, sticky='ew', padx=20, pady=5)
        
        # Frame de cálculos - Fila 3
        self.components['calculations'] = CalculationsFrame(
            self.root,
            self,
            self.on_iva_cambiado
        )
        self.components['calculations'].frame.grid(row=3, column=0, sticky='w', padx=20, pady=5)
        
        # Frame de botones - Fila 3 (misma fila que cálculos, pero a la derecha)
        self.components['buttons'] = ButtonsFrame(
            self.root,
            self.guardar_todo,
            self.limpiar_busqueda,
            self.root.quit
        )
        self.components['buttons'].frame.grid(row=3, column=0, sticky='e', padx=20, pady=5)
        
        # DEBUG: Verificar que los componentes se crearon
        print("🔍 Componentes creados:")
        for name, component in self.components.items():
            print(f"   - {name}: {component}")
        
        # DEBUG: Verificar que el frame de botones existe
        if 'buttons' in self.components:
            buttons_frame = self.components['buttons'].frame
            print(f"   - Frame de botones: {buttons_frame}")
            print(f"   - Hijos del frame de botones: {buttons_frame.winfo_children()}")
        
        # DEBUG TEMPORAL: Verificar visibilidad después de un delay
        def check_visibility():
            if 'buttons' in self.components:
                frame = self.components['buttons'].frame
                print(f"🔍 Estado del frame de botones:")
                print(f"   - Visible: {frame.winfo_viewable()}")
                print(f"   - Geometría: {frame.winfo_geometry()}")
                print(f"   - Ancho x Alto: {frame.winfo_width()}x{frame.winfo_height()}")
                print(f"   - Posición: ({frame.winfo_x()}, {frame.winfo_y()})")
                
                # Verificar cada botón
                for i, child in enumerate(frame.winfo_children()):
                    print(f"   - Botón {i}: {child.winfo_class()} - {child.cget('text')}")
                    print(f"     Visible: {child.winfo_viewable()}")
                    print(f"     Geometría: {child.winfo_geometry()}")
        
        # Ejecutar después de 100ms
        self.root.after(100, check_visibility)

    def check_overlap(self):
        """Verifica si hay componentes superpuestos"""
        print("🔍 VERIFICANDO SUPERPOSICIÓN:")
        
        # Obtener geometría de todos los frames principales
        components_geometry = {}
        for name, component in self.components.items():
            if hasattr(component, 'frame'):
                frame = component.frame
                components_geometry[name] = {
                    'x': frame.winfo_x(),
                    'y': frame.winfo_y(),
                    'width': frame.winfo_width(),
                    'height': frame.winfo_height()
                }
                print(f"   - {name}: ({frame.winfo_x()},{frame.winfo_y()}) {frame.winfo_width()}x{frame.winfo_height()}")
        
        # Verificar si algún componente está cubriendo los botones
        if 'buttons' in components_geometry:
            buttons = components_geometry['buttons']
            print(f"   📍 Botones: y={buttons['y']}, altura={buttons['height']}, fondo={buttons['y'] + buttons['height']}")
            
            for name, geom in components_geometry.items():
                if name != 'buttons':
                    component_bottom = geom['y'] + geom['height']
                    buttons_top = buttons['y']
                    
                    if component_bottom > buttons_top:
                        print(f"   ⚠️  {name} podría estar cubriendo los botones")
                        print(f"      {name} fondo: {component_bottom} > botones inicio: {buttons_top}")

    def setup_table(self):
        """Configura la tabla de productos - Fila 2 con tamaño fijo para máximo 10 registros"""
        # Frame para la tabla CON ALTURA MÍNIMA
        tabla_frame = ttk.LabelFrame(self.root, text="Detalle de Productos", padding="5")
        tabla_frame.grid(row=2, column=0, sticky='nsew', padx=20, pady=5)
        tabla_frame.columnconfigure(0, weight=1)
        tabla_frame.rowconfigure(0, weight=1)  # CAMBIO: Permitir expansión vertical
        
        # Configurar altura mínima para el frame
        tabla_frame.config(height=400)  # AUMENTAR altura para más registros
        tabla_frame.grid_propagate(False)  # Importante: no cambiar tamaño automáticamente
        
        # Frame con scrollbar para la tabla
        table_container = ttk.Frame(tabla_frame)
        table_container.grid(row=0, column=0, sticky='nsew')
        table_container.columnconfigure(0, weight=1)
        table_container.rowconfigure(0, weight=1)
        
        # Canvas y scrollbar para la tabla - MEJORADO
        canvas = tk.Canvas(table_container, bg='white')
        scrollbar = ttk.Scrollbar(table_container, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        # CONFIGURACIÓN CRÍTICA: Hacer que el frame scrollable se expanda
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        # Crear ventana en el canvas que se expanda
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw", tags="frame")
        
        # Configurar que el frame ocupe todo el ancho del canvas
        def configure_canvas(event):
            canvas.itemconfig("frame", width=event.width)
        
        canvas.bind("<Configure>", configure_canvas)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Grid del canvas y scrollbar
        canvas.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        
        # Definir headers y columnas editables
        headers = [
            'Descripción Producto', 'Cantidad', 'Precio Venta', 
            'Precio Adquisición', 'Proveedor', '# Pedido Sicar', 
            'Clave SAT', 'Fecha Recibida', 'Forma Pago'
        ]
        
        # Columnas editables (índices 3-8)
        editable_columns = [3, 4, 5, 6, 7, 8]
        
        # Obtener proveedores y crear tabla
        self.actualizar_proveedores()
        
        # CONFIGURACIÓN IMPORTANTE: Hacer que las columnas del frame scrollable se expandan
        for col in range(len(headers)):
            scrollable_frame.columnconfigure(col, weight=1)
        
        # Crear tabla editable
        self.tabla = EditableTable(
            scrollable_frame, 
            headers, 
            editable_columns, 
            self.on_tabla_edit,
            self.proveedores  # Pasar lista de proveedores para el dropdown
        )

    def actualizar_proveedores(self):
        """Actualiza la lista de proveedores desde el archivo JSON"""
        try:
            self.proveedores = self.model.obtener_proveedores()
            print(f"📋 {len(self.proveedores)} proveedores cargados")
            
            # Actualizar tabla si existe
            if hasattr(self, 'tabla'):
                self.tabla.set_proveedores(self.proveedores)
                
        except Exception as e:
            print(f"❌ Error actualizando proveedores: {e}")

    # ===== MÉTODOS DE CONTROL =====
    
    def on_iva_cambiado(self, event=None):
        """Se ejecuta cuando el usuario cambia el porcentaje de IVA"""
        try:
            iva_seleccionado = self.iva_seleccionado.get()
            porcentaje = float(iva_seleccionado.replace('%', '')) / 100
            
            from decimal import Decimal
            self.controller.set_porcentaje_iva(Decimal(str(porcentaje)))
            self.recalcular()
            
            print(f"✅ IVA cambiado a: {iva_seleccionado}")
        except Exception as e:
            print(f"❌ Error al cambiar IVA: {e}")

    def on_tabla_edit(self):
        """Se llama automáticamente cuando se edita cualquier campo en la tabla"""
        self.controller.marcar_datos_modificados()
        self.recalcular()

    def buscar_ticket(self):
        """Busca un ticket por número"""
        search_component = self.components['search']
        numero_ticket = search_component.get_ticket_number()
        
        if not numero_ticket:
            messagebox.showwarning("Advertencia", "Por favor, ingresa un número de ticket")
            search_component.focus_ticket_entry()
            return
        
        try:
            search_component.set_searching_state(True)
            self.root.update()
            
            resultado = self.controller.buscar_ticket(numero_ticket)
            
            if 'error' in resultado:
                self.limpiar_datos()
                messagebox.showerror("Error", resultado['error'])
            else:
                self.actualizar_datos_ticket(resultado)
                messagebox.showinfo("Éxito", resultado['mensaje'])
                self.components['header'].focus_requisitor()
                
        except Exception as e:
            self.limpiar_datos()
            messagebox.showerror("Error", f"No se pudo buscar el ticket: {e}")
        finally:
            search_component.set_searching_state(False)

    def actualizar_datos_ticket(self, resultado):
        """Actualiza la interfaz con los datos del ticket"""
        ticket_info = resultado['ticket_info']
        self.cliente_text.set(ticket_info['cliente'])
        self.fecha_text.set(ticket_info['fecha_recepcion'])
        
        # Limpiar campos editables
        self.requisitor_text.set("")
        self.oc_text.set("")
        self.vendedor_text.set("")
        
        # Cargar productos
        self.cargar_productos_tabla(resultado['productos'])
        self.recalcular()

    def cargar_productos_tabla(self, productos):
        """Carga los productos en la tabla"""
        self.limpiar_tabla()

        # Procesar proveedores existentes en los productos
        if productos:
            # Extraer proveedores únicos de los productos
            proveedores_unicos = set()
            for producto in productos:
                # CORRECCIÓN: Definir proveedor con valor por defecto
                proveedor = ""
                if len(producto) > 4 and producto[4]:  # Índice 4 es la columna de proveedor
                    proveedor = producto[4].strip()
                
                if proveedor:  # Ahora proveedor SIEMPRE está definido
                    proveedores_unicos.add(proveedor)
                
                # SOLO formatear Precio Venta (viene de BD)
                # NO formatear Precio Adquisición (es manual - el usuario lo llena)
                if len(producto) > 2 and producto[2]:  # Precio Venta
                    try:
                        precio = float(producto[2])
                        producto[2] = f"${precio:,.2f}"
                    except (ValueError, TypeError):
                        pass
                # Precio Adquisición (índice 3) se deja como está - el usuario lo llenará
            
            # Agregar proveedores al manager
            if proveedores_unicos:
                proveedores_agregados = self.model.proveedores_manager.agregar_proveedores_lote(list(proveedores_unicos))
                if proveedores_agregados > 0:
                    self.actualizar_proveedores()

        # DEBUG: Verificar productos antes de cargarlos
        print(f"🎯 Cargando {len(productos)} productos en la tabla:")
        for i, producto in enumerate(productos):
            print(f"   Producto {i}: {producto[0]}")  # Mostrar descripción

        if productos:
            for producto in productos:
                self.tabla.add_row(producto)
            print(f"✅ Cargados {len(productos)} productos en la tabla")
        else:
            row_data = ['No se encontraron productos para este ticket'] + [''] * 8
            self.tabla.add_row(row_data)

    def recalcular(self):
        """Recalcula todos los valores financieros"""
        try:
            datos_tabla = self.tabla.get_data()
            calculos = self.controller.calcular_finanzas(datos_tabla)
            
            # Actualizar interfaz
            self.subtotal_text.set(calculos['subtotal'])
            self.iva_text.set(calculos['iva'])
            self.total_text.set(calculos['total'])
            self.utilidad_text.set(calculos['utilidad'])
            self.margen_text.set(calculos['margen'])
            
            print(f"📊 Cálculos actualizados automáticamente:")
            print(f"   Subtotal: {calculos['subtotal']}")
            print(f"   IVA ({calculos['porcentaje_iva']}): {calculos['iva']}")
            print(f"   Total: {calculos['total']}")
            print(f"   Utilidad: {calculos['utilidad']}")
            print(f"   Margen: {calculos['margen']}")
            
        except Exception as e:
            print(f"❌ Error en cálculos: {e}")
            self.resetear_calculos()

    def resetear_calculos(self):
        """Resetea los cálculos a valores por defecto"""
        valores_default = self.controller._get_valores_financieros_por_defecto()
        self.subtotal_text.set(valores_default['subtotal'])
        self.iva_text.set(valores_default['iva'])
        self.total_text.set(valores_default['total'])
        self.utilidad_text.set(valores_default['utilidad'])
        self.margen_text.set(valores_default['margen'])

    def limpiar_tabla(self):
        """Limpia todos los elementos de la tabla"""
        self.tabla.clear()

    def limpiar_datos(self):
        """Limpia todos los datos"""
        self.cliente_text.set("")
        self.fecha_text.set("")
        self.requisitor_text.set("")
        self.oc_text.set("")
        self.vendedor_text.set("")
        self.limpiar_tabla()
        
        self.controller.limpiar_estado()
        self.resetear_calculos()

    def limpiar_busqueda(self):
        """Limpia la búsqueda actual"""
        self.components['search'].clear_ticket_entry()
        self.limpiar_datos()
        self.components['search'].focus_ticket_entry()

    def guardar_todo(self):
        """Guarda todos los datos usando el controlador"""
        # Preparar datos del formulario
        datos_formulario = {
            'cliente': self.cliente_text.get(),
            'fecha_recepcion': self.fecha_text.get(),
            'requisitor': self.requisitor_text.get().strip(),
            'oc': self.oc_text.get().strip(),
            'vendedor': self.vendedor_text.get().strip()
        }
        
        datos_tabla = self.tabla.get_data()
        
        # PROCESAR PROVEEDORES NUEVOS ANTES DE VALIDAR - CORREGIDO
        proveedores_unicos = set()
        for fila in datos_tabla:
            if len(fila) > 4 and fila[4]:  # Índice 4 es la columna de proveedor
                proveedor = fila[4].strip()
                if proveedor:
                    proveedores_unicos.add(proveedor)
        
        if proveedores_unicos:
            proveedores_agregados = self.model.proveedores_manager.agregar_proveedores_lote(list(proveedores_unicos))
            if proveedores_agregados > 0:
                self.actualizar_proveedores()  # Actualizar dropdown con nuevos proveedores
        
        validacion = self.controller.validar_datos_guardado(datos_formulario, datos_tabla)
        
        if not validacion['valido']:
            messagebox.showwarning("Advertencia", "\n".join(validacion['errores']))
            return
        
        calculos = self.controller.calcular_finanzas(datos_tabla)
        datos_completos = self.controller.preparar_datos_guardado(
            datos_formulario, datos_tabla, calculos
        )
        
        if messagebox.askyesno("Confirmar Guardado Completo", datos_completos['resumen']):
            try:
                # GUARDADO REAL EN BASE DE DATOS
                resultado = self.model.guardar_datos_ticket(datos_completos)
                
                if resultado:
                    messagebox.showinfo("Éxito", "Todos los datos guardados correctamente en la base de datos")
                    print(f"💾 Datos guardados en BD:")
                    print(f"   Ticket: {datos_completos['ticket']}")
                    print(f"   Productos: {len(datos_completos['productos'])}")
                    print(f"   Cálculos: {datos_completos['calculos']}")
                    
                    # Marcar datos como no modificados
                    self.controller.estado['datos_modificados'] = False
                else:
                    messagebox.showerror("Error", "No se pudieron guardar los datos en la base de datos")
                    
            except Exception as e:
                messagebox.showerror("Error", f"No se pudieron guardar los datos: {e}")

    # ===== PROPIEDADES PARA LOS COMPONENTES =====
    
    def get_opciones_iva(self):
        """Retorna las opciones de IVA (para el controlador)"""
        return self.controller.get_opciones_iva()