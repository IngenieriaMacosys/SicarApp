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
        """Carga los proveedores desde el archivo JSON - VERSIÓN CORREGIDA"""
        try:
            if self.proveedores_file.exists():
                with open(self.proveedores_file, 'r', encoding='utf-8') as f:
                    proveedores = json.load(f)
                    print(f"📋 {len(proveedores)} proveedores cargados desde archivo")
                    
                    # ✅ CORRECCIÓN: Asegurar que los proveedores estén en formato string
                    proveedores_strings = []
                    for proveedor in proveedores:
                        if isinstance(proveedor, dict):
                            # Extraer nombre del diccionario
                            nombre = proveedor.get('NombreProveedor') or proveedor.get('nombre') or str(proveedor)
                            proveedores_strings.append(nombre)
                        elif isinstance(proveedor, str):
                            proveedores_strings.append(proveedor)
                        else:
                            proveedores_strings.append(str(proveedor))
                    
                    print(f"✅ {len(proveedores_strings)} proveedores convertidos a formato string")
                    return proveedores_strings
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
        """Retorna la lista de proveedores en formato para el dropdown - VERSIÓN CORREGIDA"""
        # ✅ CORRECCIÓN: Asegurar que siempre retorne una lista de strings
        try:
            if not self.proveedores:
                print("⚠️ Lista de proveedores vacía, retornando valores por defecto")
                return ['Proveedor A', 'Proveedor B']
            
            # Verificar que todos los proveedores sean strings
            proveedores_validos = []
            for proveedor in self.proveedores:
                if isinstance(proveedor, str) and proveedor.strip():
                    proveedores_validos.append(proveedor)
                else:
                    print(f"⚠️ Proveedor inválido ignorado: {proveedor} (tipo: {type(proveedor)})")
            
            if not proveedores_validos:
                print("⚠️ No hay proveedores válidos, retornando valores por defecto")
                return ['Proveedor A', 'Proveedor B']
            
            print(f"✅ Retornando {len(proveedores_validos)} proveedores válidos")
            return proveedores_validos
            
        except Exception as e:
            print(f"❌ Error en obtener_proveedores: {e}")
            return ['Proveedor A', 'Proveedor B']  # Fallback seguro

    def agregar_proveedor(self, nombre_proveedor):
        """Agrega un proveedor si no existe"""
        try:
            nombre_limpio = nombre_proveedor.strip()
            if not nombre_limpio:
                print("⚠️ Intento de agregar proveedor con nombre vacío")
                return False
            
            # Verificar si ya existe (case insensitive)
            nombre_limpio_lower = nombre_limpio.lower()
            if any(p.lower() == nombre_limpio_lower for p in self.proveedores):
                print(f"⚠️ Proveedor ya existe: {nombre_limpio}")
                return False  # Ya existe
            
            # Agregar y ordenar
            self.proveedores.append(nombre_limpio)
            self.proveedores.sort(key=lambda x: x.lower())  # Ordenar case insensitive
            exito = self.guardar_proveedores()
            
            if exito:
                print(f"✅ Proveedor agregado: {nombre_limpio}")
            else:
                print(f"❌ Error guardando proveedor: {nombre_limpio}")
            return exito
        
        except Exception as e:
            print(f"❌ Error agregando proveedor: {e}")
            return False
    
    def agregar_proveedores_lote(self, lista_proveedores):
        """Agrega múltiples proveedores a la vez"""
        try:
            agregados = 0
            for proveedor in lista_proveedores:
                if self.agregar_proveedor(proveedor):
                    agregados += 1
            print(f"✅ {agregados} proveedores agregados en lote")
            return agregados
        except Exception as e:
            print(f"❌ Error agregando proveedores en lote: {e}")
            return 0
    
    def buscar_proveedor(self, texto):
        """Busca proveedores que coincidan con el texto"""
        try:
            texto = texto.lower()
            resultados = [p for p in self.proveedores if texto in p.lower()]
            print(f"🔍 Búsqueda '{texto}': {len(resultados)} resultados")
            return resultados
        except Exception as e:
            print(f"❌ Error buscando proveedores: {e}")
            return []
    
    def limpiar_proveedores(self):
        """Limpia todos los proveedores (útil para testing)"""
        try:
            self.proveedores = []
            resultado = self.guardar_proveedores()
            if resultado:
                print("✅ Todos los proveedores eliminados")
            else:
                print("❌ Error eliminando proveedores")
            return resultado
        except Exception as e:
            print(f"❌ Error limpiando proveedores: {e}")
            return False
    
    def obtener_proveedores_como_dict(self):
        """Retorna proveedores en formato diccionario para compatibilidad"""
        try:
            # Para compatibilidad con código que espera diccionarios
            proveedores_dict = []
            for proveedor in self.proveedores:
                proveedores_dict.append({
                    'NombreProveedor': proveedor,
                    'nombre': proveedor  # Ambos formatos para compatibilidad
                })
            print(f"📋 {len(proveedores_dict)} proveedores convertidos a formato diccionario")
            return proveedores_dict
        except Exception as e:
            print(f"❌ Error convirtiendo proveedores a dict: {e}")
            return [{'NombreProveedor': 'Proveedor A', 'nombre': 'Proveedor A'}, 
                   {'NombreProveedor': 'Proveedor B', 'nombre': 'Proveedor B'}]