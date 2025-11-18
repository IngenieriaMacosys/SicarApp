import json
import os
from pathlib import Path

class ProveedoresManager:
    def __init__(self):
        self.data_dir = Path("data")
        self.data_dir.mkdir(exist_ok=True)
        self.proveedores_file = self.data_dir / "proveedores.json"
        self.proveedores = self.cargar_proveedores()
    
    def cargar_proveedores(self):
        """Carga los proveedores desde el archivo JSON"""
        try:
            if self.proveedores_file.exists():
                with open(self.proveedores_file, 'r', encoding='utf-8') as f:
                    proveedores = json.load(f)
                    print(f"📋 {len(proveedores)} proveedores cargados desde archivo")
                    return proveedores
            else:
                # Crear archivo con array vacío si no existe
                with open(self.proveedores_file, 'w', encoding='utf-8') as f:
                    json.dump([], f, ensure_ascii=False, indent=2)
                print("📁 Archivo de proveedores creado")
                return []
        except Exception as e:
            print(f"❌ Error cargando proveedores: {e}")
            return []
    
    def guardar_proveedores(self):
        """Guarda los proveedores en el archivo JSON"""
        try:
            with open(self.proveedores_file, 'w', encoding='utf-8') as f:
                json.dump(self.proveedores, f, ensure_ascii=False, indent=2)
            print(f"💾 {len(self.proveedores)} proveedores guardados en archivo")
            return True
        except Exception as e:
            print(f"❌ Error guardando proveedores: {e}")
            return False
    
    def obtener_proveedores(self):
        """Retorna la lista de proveedores en formato para el dropdown"""
        return [{"NombreProveedor": p} for p in self.proveedores]
    
    def agregar_proveedor(self, nombre_proveedor):
        """Agrega un proveedor si no existe"""
        nombre_limpio = nombre_proveedor.strip()
        if not nombre_limpio:
            return False
        
        # Verificar si ya existe (case insensitive)
        nombre_limpio_lower = nombre_limpio.lower()
        if any(p.lower() == nombre_limpio_lower for p in self.proveedores):
            return False  # Ya existe
        
        # Agregar y ordenar
        self.proveedores.append(nombre_limpio)
        self.proveedores.sort(key=lambda x: x.lower())  # Ordenar case insensitive
        exito = self.guardar_proveedores()
        
        if exito:
            print(f"✅ Proveedor agregado: {nombre_limpio}")
        return exito
    
    def agregar_proveedores_lote(self, lista_proveedores):
        """Agrega múltiples proveedores a la vez"""
        agregados = 0
        for proveedor in lista_proveedores:
            if self.agregar_proveedor(proveedor):
                agregados += 1
        return agregados
    
    def buscar_proveedor(self, texto):
        """Busca proveedores que coincidan con el texto"""
        texto = texto.lower()
        return [p for p in self.proveedores if texto in p.lower()]
    
    def limpiar_proveedores(self):
        """Limpia todos los proveedores (útil para testing)"""
        self.proveedores = []
        return self.guardar_proveedores()