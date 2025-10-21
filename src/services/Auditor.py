import Pyro4
from datetime import datetime

@Pyro4.expose
class Auditor:
    def __init__(self, id_auditor):
        self.id_auditor = id_auditor
        self.registros = []
    
    def registrar_evento(self, tipo_evento, usuario_id, objeto_id, descripcion):
        """Registra un evento en el sistema de auditoría"""
        evento = {
            'timestamp': datetime.now(),
            'tipo_evento': tipo_evento,
            'usuario_id': usuario_id,
            'objeto_id': objeto_id,
            'descripcion': descripcion
        }
        self.registros.append(evento)
        return True
    
    def obtener_registros(self, usuario_id=None, fecha_inicio=None, fecha_fin=None):
        """Obtiene registros de auditoría con filtros opcionales"""
        resultados = self.registros
        
        if usuario_id:
            resultados = [r for r in resultados if r['usuario_id'] == usuario_id]
        
        if fecha_inicio:
            resultados = [r for r in resultados if r['timestamp'] >= fecha_inicio]
        
        if fecha_fin:
            resultados = [r for r in resultados if r['timestamp'] <= fecha_fin]
        
        return [
            {
                'timestamp': str(r['timestamp']),
                'tipo_evento': r['tipo_evento'],
                'usuario_id': r['usuario_id'],
                'objeto_id': r['objeto_id'],
                'descripcion': r['descripcion']
            }
            for r in resultados
        ]
    
    def limpiar_registros_antiguos(self, dias=30):
        """Limpia registros antiguos del sistema"""
        fecha_limite = datetime.now().timestamp() - (dias * 24 * 60 * 60)
        self.registros = [
            r for r in self.registros 
            if r['timestamp'].timestamp() > fecha_limite
        ]
        return True
