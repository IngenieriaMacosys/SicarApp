import tkinter as tk
from tkinter import ttk
from src.views.components import (
    EditableTable, HeaderFrame, SearchFrame, 
    CalculationsFrame, ButtonsFrame
)

class VentasUIManager:
    """Gestiona la construcción y configuración de la interfaz de usuario"""
    
    def __init__(self, root, data_manager, main_window):
        self.root = root
        self.data_manager = data_manager
        self.main_window = main_window
        self.components = {}
        self.tabla = None
    
    def setup_root_grid(self):
        """Configura el grid principal"""
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=0)   # Search
        self.root.rowconfigure(1, weight=0)   # Header  
        self.root.rowconfigure(2, weight=1)   # Table
        self.root.rowconfigure(3, weight=0)   # Cálculos + Botones
    
    def build_ui(self):
        """Construye toda la interfaz de usuario"""
        self.setup_root_grid()
        self.create_search_frame()
        self.create_header_frame()
        self.create_table()
        self.create_bottom_row()
    
    def create_search_frame(self):
        """Crea el frame de búsqueda"""
        search_component = SearchFrame(
            self.root, 
            self.main_window,  # Pasa la ventana principal como controller
            self.main_window.buscar_ticket_manager
        )
        search_component.frame.grid(row=0, column=0, sticky='ew', padx=20, pady=5)
        self.components['search'] = search_component
    
    def create_header_frame(self):
        """Crea el frame de cabecera"""
        header_component = HeaderFrame(self.root, self.data_manager)  # Pasa data_manager como main_window
        header_component.frame.grid(row=1, column=0, sticky='ew', padx=20, pady=5)
        self.components['header'] = header_component
    
    def create_table(self):
        """Crea y configura la tabla de productos"""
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
            
            # Headers de la tabla
            headers = [
                'Descripción Producto', 'Cantidad', 'Precio Venta', 
                'Precio Adquisición', 'Proveedor', '# Pedido Sicar', 
                'Clave SAT', 'Fecha Recibida', 'Forma Pago'
            ]
            
            editable_columns = [3, 4, 5, 6, 7, 8]
            
            for col in range(len(headers)):
                scrollable_frame.columnconfigure(col, weight=1)
            
            # Crear tabla
            self.tabla = EditableTable(
                scrollable_frame, 
                headers, 
                editable_columns, 
                self.main_window.on_tabla_edit,
                self.data_manager.proveedores
            )
            
            # Cargar datos de prueba
            self._cargar_datos_prueba()
            
        except Exception as e:
            print(f"❌ Error creando tabla: {e}")
            self.tabla = None
    
    def _cargar_datos_prueba(self):
        """Carga datos de prueba en la tabla"""
        try:
            if not self.tabla:
                return
            
            test_data_dict = {
                'descripcion': 'Producto prueba 1', 
                'cantidad': '1', 
                'precio_venta': '$100.00'
            }
            self.tabla.add_row(test_data_dict)
            
            test_data_list = ['Producto prueba 2', '2', '$200.00']
            self.tabla.add_row(test_data_list)
            
        except Exception as e:
            print(f"❌ Error cargando datos de prueba: {e}")
    
    def create_bottom_row(self):
        """Crea la fila inferior con cálculos y botones"""
        bottom_frame = ttk.Frame(self.root)
        bottom_frame.grid(row=3, column=0, sticky='ew', padx=20, pady=10)
        bottom_frame.columnconfigure(0, weight=1)
        bottom_frame.columnconfigure(1, weight=0)
        
        # Cálculos
        calculations_component = CalculationsFrame(
            bottom_frame, 
            self.data_manager,  # Pasa data_manager como main_window
            self.main_window.on_iva_change
        )
        calculations_component.frame.grid(row=0, column=0, sticky='w')
        self.components['calculations'] = calculations_component
        
        # Botones
        buttons_component = ButtonsFrame(
            bottom_frame, 
            self.main_window.guardar_datos,
            self.main_window.limpiar_busqueda_manager,
            self.root.quit
        )
        buttons_component.frame.grid(row=0, column=1, sticky='e')
        self.components['buttons'] = buttons_component
    
    def cargar_productos_tabla(self, productos):
        """Carga productos en la tabla"""
        try:
            if not self.tabla:
                return
                
            self.tabla.clear()
            
            if not productos:
                return
            
            for producto in productos:
                if isinstance(producto, list):
                    self.tabla.add_row(producto)
            
        except Exception as e:
            print(f"❌ Error cargando productos: {e}")
    
    def limpiar_tabla(self):
        """Limpia la tabla"""
        if self.tabla:
            self.tabla.clear()