import os

class DatabaseConfig:
    """Configuración para las bases de datos"""
    
    @staticmethod
    def get_source_config():
        """Configuración para la base de datos de consulta (origen)"""
        return {
            'host': '127.0.0.1',
            'user': 'root',
            'password': 'Macosys00Nigga',
            'database': 'sicar',  # Base de datos actual
            'port': 3306
        }
    
    @staticmethod
    def get_destination_config():
        """Configuración para la base de datos de guardado (destino)"""
        return {
            'host': '127.0.0.1',
            'user': 'root',
            'password': 'Macosys00Nigga',
            'database': 'sistemacompras',  # Nueva base de datos
            'port': 3306
        }
