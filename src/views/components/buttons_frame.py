import tkinter as tk
from tkinter import ttk

class ButtonsFrame:
    """Frame para los botones de acción - VERSIÓN CORREGIDA"""
    
    def __init__(self, parent, on_save_callback, on_clear_callback, on_quit_callback):
        self.parent = parent
        self.on_save_callback = on_save_callback
        self.on_clear_callback = on_clear_callback
        self.on_quit_callback = on_quit_callback
        self.frame = None
        self.save_button = None
        self.clear_button = None
        self.quit_button = None
        
        self.create_widgets()
    
    def create_widgets(self):
        """Crea los widgets del frame de botones - CORREGIDO"""
        # Frame para botones
        self.frame = ttk.Frame(self.parent)
        
        # ✅ CORRECCIÓN: Grid en posición consistente
        self.frame.grid(row=0, column=1, sticky='e', padx=20, pady=5)
        
        # ✅ CORRECCIÓN: Quitar weight=1 para evitar expansión no deseada
        self.frame.columnconfigure(0, weight=0)  # Botón Guardar - sin expansión
        self.frame.columnconfigure(1, weight=0)  # Botón Limpiar - sin expansión  
        self.frame.columnconfigure(2, weight=0)  # Botón Salir - sin expansión
        
        # ✅ CORRECCIÓN: Botón Guardar - estilo estándar y ancho consistente
        self.save_button = ttk.Button(
            self.frame, 
            text="💾 Guardar",
            command=self.on_save_click,
            width=12  # ✅ Mismo ancho que los otros botones
            # ❌ REMOVIDO: style='Accent.TButton' - causa problemas si no está definido
        )
        self.save_button.grid(row=0, column=0, padx=5, pady=2, sticky='ew')
        
        # Botón Limpiar
        self.clear_button = ttk.Button(
            self.frame, 
            text="🧹 Limpiar", 
            command=self.on_clear_click,
            width=12  # ✅ Ancho consistente
        )
        self.clear_button.grid(row=0, column=1, padx=5, pady=2, sticky='ew')
        
        # Botón Salir
        self.quit_button = ttk.Button(
            self.frame, 
            text="🚪 Salir", 
            command=self.on_quit_click,
            width=12  # ✅ Ancho consistente
        )
        self.quit_button.grid(row=0, column=2, padx=5, pady=2, sticky='ew')
    
    def on_save_click(self):
        """Maneja el clic en Guardar - con validación"""
        try:
            print("💾 Botón Guardar clickeado")
            if self.on_save_callback:
                self.on_save_callback()
            else:
                print("⚠️ No hay callback configurado para Guardar")
        except Exception as e:
            print(f"❌ Error en Guardar: {e}")
    
    def on_clear_click(self):
        """Maneja el clic en Limpiar - con confirmación"""
        try:
            print("🧹 Botón Limpiar clickeado")
            if self.on_clear_callback:
                if self.confirm_clear():
                    self.on_clear_callback()
            else:
                print("⚠️ No hay callback configurado para Limpiar")
        except Exception as e:
            print(f"❌ Error en Limpiar: {e}")
    
    def on_quit_click(self):
        """Maneja el clic en Salir - con confirmación"""
        try:
            print("🚪 Botón Salir clickeado")
            if self.on_quit_callback:
                if self.confirm_quit():
                    self.on_quit_callback()
            else:
                print("⚠️ No hay callback configurado para Salir")
        except Exception as e:
            print(f"❌ Error en Salir: {e}")
    
    def confirm_clear(self):
        """Pide confirmación antes de limpiar los datos"""
        from tkinter import messagebox
        response = messagebox.askyesno(
            "Confirmar Limpieza",
            "¿Estás seguro de que quieres limpiar todos los datos?\n\nSe perderán los cambios no guardados."
        )
        return response
    
    def confirm_quit(self):
        """Pide confirmación antes de salir de la aplicación"""
        from tkinter import messagebox
        response = messagebox.askyesno(
            "Confirmar Salida",
            "¿Estás seguro de que quieres salir?\n\nSe perderán los cambios no guardados."
        )
        return response
    
    def set_save_state(self, enabled=True):
        """Habilita o deshabilita el botón Guardar"""
        try:
            state = 'normal' if enabled else 'disabled'
            self.save_button.config(state=state)
            
            if enabled:
                self.save_button.config(text="💾 Guardar")
            else:
                self.save_button.config(text="💾 Guardar (No datos)")
                
        except Exception as e:
            print(f"❌ Error cambiando estado de Guardar: {e}")
    
    def set_clear_state(self, enabled=True):
        """Habilita o deshabilita el botón Limpiar"""
        try:
            state = 'normal' if enabled else 'disabled'
            self.clear_button.config(state=state)
        except Exception as e:
            print(f"❌ Error cambiando estado de Limpiar: {e}")
    
    def set_buttons_state(self, has_data=False, is_modified=False):
        """Configura el estado de todos los botones basado en el estado de la aplicación"""
        try:
            # Guardar solo habilitado si hay datos y están modificados
            save_enabled = has_data and is_modified
            self.set_save_state(save_enabled)
            
            # Limpiar habilitado si hay datos
            clear_enabled = has_data
            self.set_clear_state(clear_enabled)
            
            print(f"🔄 Estado botones: Datos={has_data}, Modificado={is_modified}")
            
        except Exception as e:
            print(f"❌ Error configurando estado de botones: {e}")
    
    def show_save_success(self):
        """Muestra feedback visual de guardado exitoso"""
        try:
            original_text = self.save_button.cget('text')
            self.save_button.config(text="✅ Guardado!")
            
            # Restaurar después de 2 segundos
            self.parent.after(2000, lambda: self.save_button.config(
                text=original_text
            ))
            
        except Exception as e:
            print(f"❌ Error mostrando éxito de guardado: {e}")
    
    def show_save_error(self):
        """Muestra feedback visual de error en guardado"""
        try:
            original_text = self.save_button.cget('text')
            self.save_button.config(text="❌ Error")
            
            # Restaurar después de 3 segundos
            self.parent.after(3000, lambda: self.save_button.config(
                text=original_text
            ))
            
        except Exception as e:
            print(f"❌ Error mostrando error de guardado: {e}")
    
    def get_frame(self):
        """Retorna el frame"""
        return self.frame
    
    def destroy(self):
        """Limpia los recursos del frame"""
        try:
            if self.frame:
                self.frame.destroy()
            print("✅ ButtonsFrame destruido correctamente")
        except Exception as e:
            print(f"❌ Error destruyendo ButtonsFrame: {e}")