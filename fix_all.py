import os

def crear_archivo(ruta, contenido):
    """Crea un archivo con el contenido especificado"""
    try:
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contenido)
        print(f"✅ {ruta}")
        return True
    except Exception as e:
        print(f"❌ Error creando {ruta}: {e}")
        return False

def main():
    base_dir = "C:/SicarApp"
    
    print("🛠️ RECREANDO TODOS LOS ARCHIVOS...")
    
    # 1. ARCHIVOS DE CONFIGURACIÓN
    crear_archivo(f"{base_dir}/src/config/__init__.py", "")
    crear_archivo(f"{base_dir}/src/config/config.py", '''class Config:
    DB_CONFIG = {
        'host': 'localhost',
        'user': 'root',
        'password': 'tu_password',
        'database': 'Sicar',
        'port': 3306
    }
''')

    # 2. ARCHIVOS DE MODELOS
    crear_archivo(f"{base_dir}/src/models/__init__.py", "")
    crear_archivo(f"{base_dir}/src/models/database.py", '''import mysql.connector
from mysql.connector import Error
from src.config.config import Config

class Database:
    def __init__(self):
        self.connection = None
        self.cursor = None
        self.connect()
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(**Config.DB_CONFIG)
            self.cursor = self.connection.cursor(dictionary=True)
            print("Conexión establecida")
        except Error as e:
            print(f"Error de conexión: {e}")
            raise
    
    def execute_query(self, query, params=None):
        try:
            self.cursor.execute(query, params or ())
            if query.strip().upper().startswith('SELECT'):
                return self.cursor.fetchall()
            else:
                self.connection.commit()
                return self.cursor.rowcount
        except Error as e:
            print(f"Error en consulta: {e}")
            self.connection.rollback()
            raise
    
    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()
''')

    crear_archivo(f"{base_dir}/src/models/sicar_model.py", '''from src.models.database import Database

class SicarModel:
    def __init__(self):
        self.db = Database()
    
    def obtener_todos_tickets(self):
        query = "SELECT NumTicketSicar, IdCliente, NombreCliente, FechaRecepcion FROM InfoSicar ORDER BY NumTicketSicar"
        return self.db.execute_query(query)
    
    def obtener_todos_clientes(self):
        query = "SELECT DISTINCT IdCliente, NombreCliente FROM InfoSicar ORDER BY NombreCliente"
        return self.db.execute_query(query)
    
    def obtener_ticket_por_numero(self, num_ticket):
        query = "SELECT NumTicketSicar, IdCliente, NombreCliente, FechaRecepcion FROM InfoSicar WHERE NumTicketSicar = %s"
        return self.db.execute_query(query, (num_ticket,))
    
    def obtener_cliente_por_id(self, id_cliente):
        query = "SELECT IdCliente, NombreCliente FROM InfoSicar WHERE IdCliente = %s LIMIT 1"
        return self.db.execute_query(query, (id_cliente,))
    
    def obtener_productos_por_ticket(self, num_ticket):
        query = "SELECT IdProducto, DescripcionProducto, Cantidad, PrecioVenta FROM TicketProductos WHERE NumTicketSicar = %s ORDER BY IdRegistro"
        return self.db.execute_query(query, (num_ticket,))
''')

    # 3. ARCHIVOS DE VISTAS
    crear_archivo(f"{base_dir}/src/views/__init__.py", "")
    crear_archivo(f"{base_dir}/src/views/main_window.py", '''import tkinter as tk
from tkinter import ttk, messagebox
from src.models.sicar_model import SicarModel

class VentasWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Sicar")
        self.root.geometry("700x500")
        
        self.model = SicarModel()
        self.tickets = []
        self.clientes = []
        
        self.crear_interfaz()
        self.cargar_datos()
    
    def cargar_datos(self):
        try:
            self.tickets = self.model.obtener_todos_tickets()
            self.clientes = self.model.obtener_todos_clientes()
            self.llenar_comboboxes()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudieron cargar los datos: {e}")
    
    def crear_interfaz(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        titulo = ttk.Label(main_frame, text="SISTEMA SICAR", font=("Arial", 14, "bold"))
        titulo.pack(pady=10)
        
        frame_sel = ttk.LabelFrame(main_frame, text="Selección", padding="10")
        frame_sel.pack(fill=tk.X, pady=5)
        
        ttk.Label(frame_sel, text="Ticket Sicar:").grid(row=0, column=0, sticky=tk.W, pady=2)
        self.ticket_var = tk.StringVar()
        self.combo_tickets = ttk.Combobox(frame_sel, textvariable=self.ticket_var, state="readonly", width=40)
        self.combo_tickets.grid(row=0, column=1, padx=5, pady=2)
        
        ttk.Label(frame_sel, text="Cliente:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.cliente_var = tk.StringVar()
        self.combo_clientes = ttk.Combobox(frame_sel, textvariable=self.cliente_var, state="readonly", width=40)
        self.combo_clientes.grid(row=1, column=1, padx=5, pady=2)
        
        frame_info = ttk.LabelFrame(main_frame, text="Información", padding="10")
        frame_info.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self.texto = tk.Text(frame_info, height=10)
        scroll = ttk.Scrollbar(frame_info, orient=tk.VERTICAL, command=self.texto.yview)
        self.texto.configure(yscrollcommand=scroll.set)
        
        self.texto.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        
        frame_btn = ttk.Frame(main_frame)
        frame_btn.pack(pady=10)
        
        ttk.Button(frame_btn, text="Actualizar", command=self.cargar_datos).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_btn, text="Salir", command=self.root.quit).pack(side=tk.LEFT, padx=5)
    
    def llenar_comboboxes(self):
        if self.tickets:
            tickets_val = [f"{t['NumTicketSicar']} - {t['NombreCliente']}" for t in self.tickets]
            self.combo_tickets['values'] = tickets_val
        
        if self.clientes:
            clientes_val = [f"{c['IdCliente']} - {c['NombreCliente']}" for c in self.clientes]
            self.combo_clientes['values'] = clientes_val
        
        self.texto.delete(1.0, tk.END)
        self.texto.insert(tk.END, f"Tickets: {len(self.tickets)}, Clientes: {len(self.clientes)}")
''')

    # 4. ARCHIVO MAIN
    crear_archivo(f"{base_dir}/main.py", '''import tkinter as tk
from src.views.ventas_calculo.ventas_window import VentasWindow

def main():
    try:
        root = tk.Tk()
        app = VentasWindow(root)
        root.mainloop()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
''')

    print("\\n🎉 ¡ARCHIVOS RECREADOS!")
    print("🚀 Ejecuta: python main.py")

if __name__ == "__main__":
    main()
    