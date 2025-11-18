import mysql.connector
from mysql.connector import Error
from src.config.config import DatabaseConfig  # Cambia esta importación

class DestinationDatabase:
    """Conexión dedicada para guardar datos en la base de datos destino"""
    
    def __init__(self):
        self.connection = None
        self.config = DatabaseConfig.get_destination_config()  # Usa la misma clase
        self.connect()
    
    def connect(self):
        """Establece conexión con la base de datos destino"""
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                print("✅ Conexión establecida con la base de datos DESTINO")
        except Error as e:
            print(f"❌ Error conectando a la base de datos DESTINO: {e}")
            self.connection = None
    
    def execute_query(self, query, params=None):
        """Ejecuta una consulta en la base de datos destino"""
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            # Si es SELECT, retornar resultados
            if query.strip().upper().startswith('SELECT'):
                result = cursor.fetchall()
            else:
                # Para INSERT, UPDATE, DELETE
                self.connection.commit()
                result = cursor.rowcount
            
            cursor.close()
            return result
            
        except Error as e:
            print(f"❌ Error en consulta DESTINO: {e}")
            if self.connection:
                self.connection.rollback()
            return None
    
    def close(self):
        """Cierra la conexión"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("🔌 Conexión DESTINO cerrada")