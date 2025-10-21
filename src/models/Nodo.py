import Pyro4

@Pyro4.expose
class Nodo:
    def __init__(self, id_nodo, direccion, puerto):
        self.id_nodo = id_nodo
        self.direccion = direccion
        self.puerto = puerto
        self.activo = True
        self.objetos_alojados = {}
        self.carga = 0
    
    def registrar_objeto(self, tipo_objeto, id_objeto, uri):
        """Registra un objeto alojado en este nodo"""
        self.objetos_alojados[id_objeto] = {
            'tipo': tipo_objeto,
            'uri': uri
        }
        self.carga += 1
        return True
    
    def eliminar_objeto(self, id_objeto):
        """Elimina un objeto del nodo"""
        if id_objeto in self.objetos_alojados:
            del self.objetos_alojados[id_objeto]
            self.carga -= 1
            return True
        return False
    
    def obtener_estado(self):
        """Obtiene el estado actual del nodo"""
        return {
            'id_nodo': self.id_nodo,
            'direccion': self.direccion,
            'puerto': self.puerto,
            'activo': self.activo,
            'carga': self.carga,
            'objetos_count': len(self.objetos_alojados)
        }
    
    def verificar_salud(self):
        """Verifica el estado de salud del nodo"""
        return self.activo
    
    def replicar_datos(self, datos):
        """Recibe datos replicados de otro nodo"""
        return True
