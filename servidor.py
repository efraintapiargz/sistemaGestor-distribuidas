import Pyro4
from src.models.Usuario import Usuario
from src.models.Archivo import Archivo
from src.services.Auditor import Auditor
from src.models.Nodo import Nodo
from src.controllers.ControladorSeguridad import ControladorSeguridad
from src.services.BalanceadorCarga import BalanceadorCarga

def iniciar_servidor():
    # Configuración del servidor Pyro4
    daemon = Pyro4.Daemon(host="localhost", port=9091)
    ns = Pyro4.locateNS()
    
    # Crear instancias de los objetos
    usuario = Usuario(1, "Admin", "admin@sistema.com", hash("password123"))
    archivo = Archivo(1, "documento.txt", "/datos/documento.txt", 0, 1)
    auditor = Auditor(1)
    nodo = Nodo(1, "localhost", 9091)
    controlador_seguridad = ControladorSeguridad(1)
    balanceador_carga = BalanceadorCarga(1)
    
    # Registrar objetos en el daemon
    uri_usuario = daemon.register(usuario)
    uri_archivo = daemon.register(archivo)
    uri_auditor = daemon.register(auditor)
    uri_nodo = daemon.register(nodo)
    uri_controlador = daemon.register(controlador_seguridad)
    uri_balanceador = daemon.register(balanceador_carga)
    
    # Registrar en el servidor de nombres
    ns.register("sistema.usuario", uri_usuario, safe=True)
    ns.register("sistema.archivo", uri_archivo, safe=True)
    ns.register("sistema.auditor", uri_auditor, safe=True)
    ns.register("sistema.nodo", uri_nodo, safe=True)
    ns.register("sistema.controlador_seguridad", uri_controlador, safe=True)
    ns.register("sistema.balanceador_carga", uri_balanceador, safe=True)
    
    print("Servidor iniciado en localhost:9091")
    print("Objetos registrados:")
    print(f"- Usuario: {uri_usuario}")
    print(f"- Archivo: {uri_archivo}")
    print(f"- Auditor: {uri_auditor}")
    print(f"- Nodo: {uri_nodo}")
    print(f"- ControladorSeguridad: {uri_controlador}")
    print(f"- BalanceadorCarga: {uri_balanceador}")
    print("\nServidor listo y esperando conexiones...")
    
    daemon.requestLoop()

if __name__ == "__main__":
    iniciar_servidor()
