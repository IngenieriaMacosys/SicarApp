import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class EditableTable:
    def __init__(self, parent, headers, editable_columns, on_edit_callback, proveedores=None, proveedores_manager=None):
        self.parent = parent
        self.headers = headers
        self.editable_columns = editable_columns
        self.on_edit_callback = on_edit_callback
        self.proveedores = proveedores if proveedores is not None else []
        self.proveedores_manager = proveedores_manager
        
        # DEBUG
        print(f"🔍 EditableTable - Manager recibido: {self.proveedores_manager is not None}")
        if self.proveedores_manager:
            print(f"📋 EditableTable - Manager tiene {len(getattr(self.proveedores_manager, 'proveedores', []))} proveedores")
        
        self.rows = []
        self.widgets = []
        
        self.create_table()

    def set_proveedores(self, proveedores):
        """Actualiza la lista de proveedores - VERSIÓN CORREGIDA Y MEJORADA"""
        try:
            self.proveedores = proveedores if proveedores is not None else []
            print(f"🔄 Actualizando proveedores en tabla: {len(self.proveedores)} proveedores")
    
            # Actualizar todos los combobox existentes
            for row_widgets in self.widgets:
                for col, widget in enumerate(row_widgets):
                    if col == 4:  # Columna de proveedor (índice 4)
                        if isinstance(widget, ttk.Combobox):
                            try:
                                # ✅ CORRECCIÓN: Manejar diferentes formatos de proveedores
                                if self.proveedores:
                                    if isinstance(self.proveedores[0], dict):
                                        # Proveedores son diccionarios - extraer nombres
                                        proveedor_values = [p.get('NombreProveedor', str(p)) for p in self.proveedores]
                                    else:
                                        # Proveedores son strings directamente
                                        proveedor_values = self.proveedores
                                    
                                    # Actualizar valores del combobox
                                    widget['values'] = proveedor_values
                                    print(f"✅ Combobox actualizado con {len(proveedor_values)} proveedores")
                                else:
                                    widget['values'] = []
                                    print("⚠️ Combobox actualizado con lista vacía (sin proveedores)")
                                    
                            except Exception as e:
                                print(f"❌ Error actualizando combobox: {e}")
                                # Fallback seguro
                                widget['values'] = self.proveedores if self.proveedores else []
                        else:
                            print(f"⚠️ Widget en columna {col} no es un Combobox: {type(widget)}")
        except Exception as e:
            print(f"❌ Error en set_proveedores: {e}")

    def create_table(self):
        """Crea la tabla con headers"""
        try:
            # Headers
            for col, header in enumerate(self.headers):
                label = ttk.Label(self.parent, text=header, font=('Arial', 9, 'bold'))
                label.grid(row=0, column=col, padx=2, pady=2, sticky='ew')
            
            # Configurar grid
            for col in range(len(self.headers)):
                self.parent.columnconfigure(col, weight=1)
        except Exception as e:
            print(f"❌ Error creando tabla: {e}")
    
    def add_row(self, row_data=None):
        """Agrega una nueva fila a la tabla - VERSIÓN MEJORADA CON MANEJO DE ERRORES"""
        try:
            if row_data is None:
                row_data = [''] * len(self.headers)
            
            # Asegurarse de que row_data sea una lista
            if not isinstance(row_data, list):
                row_data = list(row_data) if hasattr(row_data, '__iter__') else [str(row_data)]
            
            row_index = len(self.rows) + 1
            row_widgets = []
            
            # Asegurarse de que row_data tenga la longitud correcta
            if len(row_data) < len(self.headers):
                row_data = row_data + [''] * (len(self.headers) - len(row_data))
            elif len(row_data) > len(self.headers):
                row_data = row_data[:len(self.headers)]
            
            for col, value in enumerate(row_data):
                try:
                    # Asegurarse de que value sea string
                    if value is None:
                        value = ''
                    elif not isinstance(value, str):
                        value = str(value)
                        
                    if col in self.editable_columns:
                        if col == 4:  # Columna de Proveedor - usar Combobox
                            widget = self.create_proveedor_combobox(row_index, col, value)
                        elif col == 7:  # Columna de Fecha Recibida
                            widget = self.create_date_entry(row_index, col, value)
                        else:  # Otras columnas editables - usar Entry
                            widget = self.create_entry(row_index, col, value)
                    else:
                        # Columnas no editables
                        widget = ttk.Label(self.parent, text=value, background='white')
                    
                    widget.grid(row=row_index, column=col, padx=2, pady=1, sticky='ew')
                    row_widgets.append(widget)
                
                except Exception as col_error:
                    print(f"❌ Error creando widget para columna {col}: {col_error}")
                    # Crear widget de fallback
                    fallback_widget = ttk.Label(self.parent, text=value, background='white')
                    fallback_widget.grid(row=row_index, column=col, padx=2, pady=1, sticky='ew')
                    row_widgets.append(fallback_widget)
            
            self.rows.append(row_data)
            self.widgets.append(row_widgets)
            
            print(f"✅ Fila {row_index} agregada exitosamente")
            return True
            
        except Exception as e:
            print(f"❌ ERROR en add_row: {e}")
            return False

    def create_proveedor_combobox(self, row, col, value):
        """Crea un Combobox para seleccionar proveedor - VERSIÓN CORREGIDA Y ROBUSTA"""
        try:
            # ✅ CORRECCIÓN: Manejo robusto de diferentes formatos de proveedores
            proveedor_values = []
            
            if self.proveedores:
                if isinstance(self.proveedores[0], dict):
                    # Proveedores son diccionarios - extraer nombres
                    proveedor_values = [p.get('NombreProveedor', str(p)) for p in self.proveedores]
                else:
                    # Proveedores son strings directamente
                    proveedor_values = self.proveedores
            else:
                print("⚠️ No hay proveedores disponibles para el combobox")
                proveedor_values = ['Proveedor A', 'Proveedor B']  # Valores por defecto
            
            combobox = ttk.Combobox(
                self.parent, 
                values=proveedor_values,
                state='normal',
                width=15
            )
            
            # Establecer valor inicial
            if value and value.strip():
                combobox.set(value)
            elif proveedor_values:
                combobox.set('')  # Valor vacío por defecto
            
            # Eventos para el combobox
            combobox.bind('<<ComboboxSelected>>', lambda e, r=row, c=col: self.on_edit(r, c))
            combobox.bind('<FocusOut>', lambda e, r=row, c=col: self.on_proveedor_focus_out(r, c))
            combobox.bind('<Return>', lambda e, r=row, c=col: self.on_edit(r, c))
            
            print(f"✅ Combobox creado con {len(proveedor_values)} opciones")
            return combobox
        
        except Exception as e:
            print(f"❌ Error creando combobox: {e}")
            # Fallback a Entry normal
            entry = ttk.Entry(self.parent, width=15)
            if value:
                entry.insert(0, value)
            entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_edit(r, c))
            print("✅ Entry de fallback creado para proveedor")
            return entry

    def create_entry(self, row, col, value):
        """Crea un Entry para celdas editables"""
        try:
            entry = ttk.Entry(self.parent, width=12)
            
            # Insertar valor (sin formateo inicial para Precio Adquisición)
            if value:
                entry.insert(0, str(value))
            
            # Configurar eventos específicos para moneda en columnas de precio
            if col in [2, 3]:  # Precio Venta (2) y Precio Adquisición (3)
                entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_currency_edit(r, c))
                entry.bind('<FocusOut>', lambda e, r=row, c=col: self.on_currency_focus_out(r, c))
            else:
                entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_edit(r, c))
            
            return entry
        except Exception as e:
            print(f"❌ Error creando entry: {e}")
            # Fallback a label
            return ttk.Label(self.parent, text=value, background='white')

    def on_currency_edit(self, row, col):
        """Maneja edición de campos de moneda mientras escribe"""
        try:
            widget = self.widgets[row-1][col]
            if hasattr(widget, 'get'):
                self.on_edit(row, col)
        except Exception as e:
            print(f"❌ Error en on_currency_edit: {e}")

    def on_currency_focus_out(self, row, col):
        """Formatea el campo de moneda cuando pierde el foco"""
        try:
            widget = self.widgets[row-1][col]
            if hasattr(widget, 'get'):
                current_text = widget.get()
                if current_text and current_text.strip():
                    try:
                        clean_text = current_text.replace('$', '').replace(',', '').strip()
                        if clean_text:
                            numeric_value = float(clean_text)
                            formatted_value = f"${numeric_value:,.2f}"
                            widget.delete(0, tk.END)
                            widget.insert(0, formatted_value)
                            self.rows[row-1][col] = formatted_value
                            if self.on_edit_callback:
                                self.on_edit_callback()
                    except ValueError:
                        pass
        except Exception as e:
            print(f"❌ Error en on_currency_focus_out: {e}")

    def on_proveedor_focus_out(self, row, col):
        """Se ejecuta cuando el combobox de proveedor pierde el foco - AHORA GUARDA EN JSON"""
        try:
            widget = self.widgets[row-1][col]
            if isinstance(widget, ttk.Combobox):
                proveedor_text = widget.get().strip()
                if proveedor_text:
                    current_values = widget['values']
                    if proveedor_text not in current_values:
                        print(f"🆕 Nuevo proveedor detectado: '{proveedor_text}'")
                        
                        if self.proveedores_manager:
                            print(f"🔍 Intentando guardar proveedor '{proveedor_text}'...")
                            exito = self.proveedores_manager.agregar_proveedor(proveedor_text)
                            if exito:
                                print(f"✅ Proveedor '{proveedor_text}' guardado en JSON")
                                if proveedor_text not in self.proveedores:
                                    self.proveedores.append(proveedor_text)
                                    self.actualizar_combobox_con_nuevo_proveedor(proveedor_text)
                            else:
                                print(f"⚠️ No se pudo guardar el proveedor '{proveedor_text}' en JSON")
                        else:
                            print(f"❌ ERROR: No hay manager de proveedores disponible")
                        
                        new_values = list(current_values) + [proveedor_text]
                        widget['values'] = new_values
                    
                    self.on_edit(row, col)
        except Exception as e:
            print(f"❌ Error en on_proveedor_focus_out: {e}")

    def create_date_entry(self, row, col, value):
        """Crea un DateEntry para fechas"""
        try:
            from tkcalendar import DateEntry
            date_entry = DateEntry(
                self.parent,
                width=12,
                background='darkblue',
                foreground='white',
                borderwidth=2,
                date_pattern='yyyy-mm-dd'
            )
            if value:
                date_entry.set_date(value)
            date_entry.bind('<<DateEntrySelected>>', lambda e, r=row, c=col: self.on_edit(r, c))
            return date_entry
        except ImportError:
            # Fallback a Entry normal si tkcalendar no está disponible
            entry = ttk.Entry(self.parent, width=12)
            if value:
                entry.insert(0, value)
            entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_edit(r, c))
            return entry
        except Exception as e:
            print(f"❌ Error creando date entry: {e}")
            # Fallback final
            return ttk.Entry(self.parent, width=12)
    
    def on_edit(self, row, col):
        """Maneja los eventos de edición"""
        try:
            widget = self.widgets[row-1][col]
            if isinstance(widget, ttk.Combobox):
                new_value = widget.get()
            elif hasattr(widget, 'get'):
                new_value = widget.get()
            else:
                new_value = widget.cget('text')
            
            # Actualizar datos
            self.rows[row-1][col] = new_value
            
            # Llamar callback
            if self.on_edit_callback:
                self.on_edit_callback()
        except Exception as e:
            print(f"❌ Error en on_edit: {e}")
    
    def get_data(self):
        """Retorna todos los datos de la tabla"""
        try:
            data = []
            for i, row_widgets in enumerate(self.widgets):
                row_data = []
                for col, widget in enumerate(row_widgets):
                    try:
                        if isinstance(widget, ttk.Combobox):
                            row_data.append(widget.get())
                        elif hasattr(widget, 'get'):
                            row_data.append(widget.get())
                        else:
                            row_data.append(widget.cget('text'))
                    except Exception as e:
                        print(f"❌ Error obteniendo dato de celda {i},{col}: {e}")
                        row_data.append("")
                data.append(row_data)
            return data
        except Exception as e:
            print(f"❌ Error en get_data: {e}")
            return []
    
    def clear(self):
        """Limpia todas las filas de la tabla"""
        try:
            for row_widgets in self.widgets:
                for widget in row_widgets:
                    try:
                        widget.destroy()
                    except Exception as e:
                        print(f"❌ Error destruyendo widget: {e}")
            self.rows = []
            self.widgets = []
            print("✅ Tabla limpiada exitosamente")
        except Exception as e:
            print(f"❌ Error limpiando tabla: {e}")

    def actualizar_combobox_con_nuevo_proveedor(self, nuevo_proveedor):
        """Actualiza todos los combobox existentes con el nuevo proveedor"""
        try:
            for row_widgets in self.widgets:
                for col, widget in enumerate(row_widgets):
                    if col == 4 and isinstance(widget, ttk.Combobox):  # Columna de proveedor
                        current_values = list(widget['values'])
                        if nuevo_proveedor not in current_values:
                            widget['values'] = current_values + [nuevo_proveedor]
            print(f"✅ Todos los combobox actualizados con '{nuevo_proveedor}'")
        except Exception as e:
            print(f"❌ Error actualizando combobox: {e}")