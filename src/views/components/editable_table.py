import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

class EditableTable:
    def __init__(self, parent, headers, editable_columns, on_edit_callback, proveedores=None):
        self.parent = parent
        self.headers = headers
        self.editable_columns = editable_columns
        self.on_edit_callback = on_edit_callback
        self.proveedores = proveedores if proveedores is not None else []
        self.rows = []
        self.widgets = []
        
        self.create_table()
    
    def set_proveedores(self, proveedores):
        """Actualiza la lista de proveedores"""
        self.proveedores = proveedores
        # Actualizar todos los combobox existentes
        for row_widgets in self.widgets:
            for col, widget in enumerate(row_widgets):
                if col == 4:  # Columna de proveedor (índice 4)
                    if isinstance(widget, ttk.Combobox):
                        widget['values'] = [p['NombreProveedor'] for p in self.proveedores]
    
    def create_table(self):
        """Crea la tabla con headers"""
        # Headers
        for col, header in enumerate(self.headers):
            label = ttk.Label(self.parent, text=header, font=('Arial', 9, 'bold'))
            label.grid(row=0, column=col, padx=2, pady=2, sticky='ew')
        
        # Configurar grid
        for col in range(len(self.headers)):
            self.parent.columnconfigure(col, weight=1)
    
    def add_row(self, row_data=None):
        """Agrega una nueva fila a la tabla"""
        if row_data is None:
            row_data = [''] * len(self.headers)
        
        row_index = len(self.rows) + 1
        row_widgets = []
        
        for col, value in enumerate(row_data):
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
        
        self.rows.append(row_data)
        self.widgets.append(row_widgets)
    
    def create_proveedor_combobox(self, row, col, value):
        """Crea un Combobox para seleccionar proveedor"""
        proveedor_names = [p['NombreProveedor'] for p in self.proveedores]
        
        combobox = ttk.Combobox(
            self.parent, 
            values=proveedor_names,
            state='normal',  # Permitir escribir nuevo proveedor
            width=15
        )
        combobox.set(value)
        
        # Eventos para el combobox
        combobox.bind('<<ComboboxSelected>>', lambda e, r=row, c=col: self.on_edit(r, c))
        combobox.bind('<FocusOut>', lambda e, r=row, c=col: self.on_proveedor_focus_out(r, c))
        combobox.bind('<Return>', lambda e, r=row, c=col: self.on_edit(r, c))
        
        return combobox
    
    def on_proveedor_focus_out(self, row, col):
        """Se ejecuta cuando el combobox de proveedor pierde el foco"""
        widget = self.widgets[row-1][col]
        if isinstance(widget, ttk.Combobox):
            proveedor_text = widget.get().strip()
            if proveedor_text and proveedor_text not in widget['values']:
                # Proveedor nuevo, podríamos guardarlo automáticamente
                self.on_edit(row, col)
    
    def create_entry(self, row, col, value):
        """Crea un Entry para celdas editables"""
        entry = ttk.Entry(self.parent, width=12)
        
        # Insertar valor (sin formateo inicial para Precio Adquisición)
        entry.insert(0, str(value) if value is not None else "")
        
        # Configurar eventos específicos para moneda en columnas de precio
        if col in [2, 3]:  # Precio Venta (2) y Precio Adquisición (3)
            entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_currency_edit(r, c))
            entry.bind('<FocusOut>', lambda e, r=row, c=col: self.on_currency_focus_out(r, c))
        else:
            entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_edit(r, c))
        
        return entry

    def on_currency_edit(self, row, col):
        """Maneja edición de campos de moneda mientras escribe"""
        widget = self.widgets[row-1][col]
        
        if hasattr(widget, 'get'):
            current_text = widget.get()
            
            # Permitir escritura libre mientras teclea
            # Solo actualizar el dato
            self.on_edit(row, col)

    def on_currency_focus_out(self, row, col):
        """Formatea el campo de moneda cuando pierde el foco"""
        widget = self.widgets[row-1][col]
        
        if hasattr(widget, 'get'):
            current_text = widget.get()
            
            if current_text and current_text.strip():
                try:
                    # Remover cualquier formato existente y caracteres no numéricos
                    clean_text = current_text.replace('$', '').replace(',', '').strip()
                    if clean_text:
                        numeric_value = float(clean_text)
                        
                        # Formatear como moneda
                        formatted_value = f"${numeric_value:,.2f}"
                        
                        # Actualizar el widget
                        widget.delete(0, tk.END)
                        widget.insert(0, formatted_value)
                        
                        # Actualizar datos internos
                        self.rows[row-1][col] = formatted_value
                        
                        # Llamar callback
                        if self.on_edit_callback:
                            self.on_edit_callback()
                            
                except ValueError:
                    # Si no es un número válido, dejar como está
                    pass
    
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
            entry.insert(0, value)
            entry.bind('<KeyRelease>', lambda e, r=row, c=col: self.on_edit(r, c))
            return entry
    
    def on_edit(self, row, col):
        """Maneja los eventos de edición"""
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
    
    def get_data(self):
        """Retorna todos los datos de la tabla"""
        data = []
        for i, row_widgets in enumerate(self.widgets):
            row_data = []
            for col, widget in enumerate(row_widgets):
                if isinstance(widget, ttk.Combobox):
                    row_data.append(widget.get())
                elif hasattr(widget, 'get'):
                    row_data.append(widget.get())
                else:
                    row_data.append(widget.cget('text'))
            data.append(row_data)
        return data
    
    def clear(self):
        """Limpia todas las filas de la tabla"""
        for row_widgets in self.widgets:
            for widget in row_widgets:
                widget.destroy()
        self.rows = []
        self.widgets = []