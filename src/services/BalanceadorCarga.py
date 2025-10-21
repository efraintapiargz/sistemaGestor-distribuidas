import Pyro4

@Pyro4.expose
class BalanceadorCarga:
    def __init__(self, id_balanceador):
        self.id_balanceador = id_balanceador
        self.nodos = {}
        self.algoritmo = 'round_robin'
        self.indice_actual = 0
    
    def registrar_nodo(self, id_nodo, uri_nodo):
        """Registra un nuevo nodo en el balanceador"""
        self.nodos[id_nodo] = {
            'uri': uri_nodo,
            'carga': 0,
            'activo': True
        }
        return True
    
    def eliminar_nodo(self, id_nodo):
        """Elimina un nodo del balanceador"""
        if id_nodo in self.nodos:
            del self.nodos[id_nodo]
            return True
        return False
    
    def seleccionar_nodo(self):
        """Selecciona el nodo óptimo según el algoritmo de balanceo"""
        nodos_activos = [
            (id_nodo, info) 
            for id_nodo, info in self.nodos.items() 
            if info['activo']
        ]
        
        if not nodos_activos:
            return None
        
        if self.algoritmo == 'round_robin':
            nodo_seleccionado = nodos_activos[self.indice_actual % len(nodos_activos)]
            self.indice_actual += 1
            return nodo_seleccionado[0]
        
        elif self.algoritmo == 'least_connections':
            nodo_seleccionado = min(nodos_activos, key=lambda x: x[1]['carga'])
            return nodo_seleccionado[0]
        
        return None
    
    def actualizar_carga_nodo(self, id_nodo, carga):
        """Actualiza la carga de un nodo específico"""
        if id_nodo in self.nodos:
            self.nodos[id_nodo]['carga'] = carga
            return True
        return False
    
    def obtener_estado_nodos(self):
        """Obtiene el estado de todos los nodos"""
        return {
            id_nodo: {
                'carga': info['carga'],
                'activo': info['activo']
            }
            for id_nodo, info in self.nodos.items()
        }
    
    def cambiar_algoritmo(self, nuevo_algoritmo):
        """Cambia el algoritmo de balanceo"""
        if nuevo_algoritmo in ['round_robin', 'least_connections']:
            self.algoritmo = nuevo_algoritmo
            return True
        return False
