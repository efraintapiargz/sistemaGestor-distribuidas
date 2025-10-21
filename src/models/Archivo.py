import Pyro4
from datetime import datetime

@Pyro4.expose
class Archivo:
    def __init__(self, id_archivo, nombre, ruta, tamaño, propietario_id):
        self.id_archivo = id_archivo
        self.nombre = nombre
        self.ruta = ruta
        self.tamaño = tamaño
        self.propietario_id = propietario_id
        self.fecha_creacion = datetime.now()
        self.fecha_modificacion = datetime.now()
        self.contenido = b''
    
    def leer(self):
        """Lee el contenido del archivo"""
        return self.contenido
    
    def escribir(self, contenido):
        """Escribe contenido en el archivo"""
        self.contenido = contenido
        self.tamaño = len(contenido)
        self.fecha_modificacion = datetime.now()
        return True
    
    def obtener_metadata(self):
        """Obtiene los metadatos del archivo"""
        return {
            'id_archivo': self.id_archivo,
            'nombre': self.nombre,
            'ruta': self.ruta,
            'tamaño': self.tamaño,
            'propietario_id': self.propietario_id,
            'fecha_creacion': str(self.fecha_creacion),
            'fecha_modificacion': str(self.fecha_modificacion)
        }
    
    def eliminar(self):
        """Elimina el archivo"""
        self.contenido = b''
        return True
