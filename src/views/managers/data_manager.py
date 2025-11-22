class DataManager:
    """
    Manager compartido para operaciones de datos entre ventanas.
    Gestiona cache y estado compartido.
    """
    
    def __init__(self):
        self.cache = {}
        self.shared_state = {}
    
    # ===== MÉTODOS DE CACHE =====
    
    def get_cached_data(self, key, default=None):
        """
        Obtiene datos del cache.
        
        Args:
            key: Clave del dato
            default: Valor por defecto si no existe
            
        Returns:
            El dato cacheado o el valor por defecto
        """
        return self.cache.get(key, default)
    
    def set_cached_data(self, key, data, ttl=None):
        """
        Guarda datos en el cache.
        
        Args:
            key: Clave del dato
            data: Dato a cachear
            ttl: Time To Live en segundos (opcional)
        """
        cache_entry = {
            'data': data,
            'timestamp': self.get_current_timestamp(),
            'ttl': ttl
        }
        self.cache[key] = cache_entry
    
    def clear_cache(self, key=None):
        """
        Limpia el cache.
        
        Args:
            key: Si se especifica, limpia solo esa clave
        """
        if key:
            self.cache.pop(key, None)
        else:
            self.cache.clear()
    
    def cleanup_expired_cache(self):
        """Limpia entradas de cache expiradas"""
        current_time = self.get_current_timestamp()
        expired_keys = []
        
        for key, entry in self.cache.items():
            if entry['ttl'] and (current_time - entry['timestamp']) > entry['ttl']:
                expired_keys.append(key)
        
        for key in expired_keys:
            del self.cache[key]
        
        if expired_keys:
            print(f"🧹 Limpiadas {len(expired_keys)} entradas de cache expiradas")
    
    # ===== MÉTODOS DE ESTADO COMPARTIDO =====
    
    def set_shared_state(self, key, value):
        """Guarda estado compartido entre ventanas"""
        self.shared_state[key] = value
    
    def get_shared_state(self, key, default=None):
        """Obtiene estado compartido entre ventanas"""
        return self.shared_state.get(key, default)
    
    def clear_shared_state(self, key=None):
        """Limpia el estado compartido"""
        if key:
            self.shared_state.pop(key, None)
        else:
            self.shared_state.clear()
    
    # ===== MÉTODOS DE UTILIDAD =====
    
    def get_current_timestamp(self):
        """Obtiene timestamp actual en segundos"""
        import time
        return time.time()
    
    def get_cache_stats(self):
        """Obtiene estadísticas del cache"""
        return {
            'total_entries': len(self.cache),
            'cache_keys': list(self.cache.keys())
        }