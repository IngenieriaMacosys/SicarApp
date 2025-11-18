import mysql.connector
from mysql.connector import Error
from src.config.config import DatabaseConfig  # Cambia Config por DatabaseConfig

class Database:
    """Conexión a la base de datos de origen (consultas)"""
    
    def __init__(self):
        self.connection = None
        self.config = DatabaseConfig.get_source_config()  # Usa el método correcto
        self.connect()
    
    def connect(self):
        """Establece conexión con la base de datos"""
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                print("✅ Conexión establecida con la base de datos ORIGEN")
        except Error as e:
            print(f"❌ Error conectando a la base de datos ORIGEN: {e}")
            self.connection = None
    
    def execute_query(self, query, params=None):
        """Ejecuta una consulta en la base de datos"""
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
            print(f"❌ Error en consulta ORIGEN: {e}")
            if self.connection:
                self.connection.rollback()
            return None
    
    def close(self):
        """Cierra la conexión"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("🔌 Conexión ORIGEN cerrada")
