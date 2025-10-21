import Pyro4

def main():
    # Conectar al servidor de nombres
    ns = Pyro4.locateNS()
    
    # Obtener referencias a los objetos remotos
    usuario = Pyro4.Proxy("PYRONAME:sistema.usuario")
    archivo = Pyro4.Proxy("PYRONAME:sistema.archivo")
    auditor = Pyro4.Proxy("PYRONAME:sistema.auditor")
    nodo = Pyro4.Proxy("PYRONAME:sistema.nodo")
    controlador = Pyro4.Proxy("PYRONAME:sistema.controlador_seguridad")
    balanceador = Pyro4.Proxy("PYRONAME:sistema.balanceador_carga")
    
    print("=== Sistema Distribuido de Gestión ===\n")
    
    # Pruebas de Usuario
    print("1. Pruebas de Usuario:")
    info_usuario = usuario.obtener_info()
    print(f"   Info usuario: {info_usuario}")
    auth_result = usuario.autenticar("password123")
    print(f"   Autenticación exitosa: {auth_result}")
    
    # Pruebas de Archivo
    print("\n2. Pruebas de Archivo:")
    archivo.escribir(b"Contenido de prueba del archivo")
    metadata = archivo.obtener_metadata()
    print(f"   Metadata del archivo: {metadata}")
    
    # Pruebas de Auditor
    print("\n3. Pruebas de Auditor:")
    auditor.registrar_evento("LOGIN", 1, 1, "Usuario autenticado")
    auditor.registrar_evento("WRITE", 1, 1, "Archivo modificado")
    registros = auditor.obtener_registros()
    print(f"   Total de registros: {len(registros)}")
    
    # Pruebas de Nodo
    print("\n4. Pruebas de Nodo:")
    nodo.registrar_objeto("Usuario", 1, "PYRONAME:sistema.usuario")
    estado_nodo = nodo.obtener_estado()
    print(f"   Estado del nodo: {estado_nodo}")
    
    # Pruebas de ControladorSeguridad
    print("\n5. Pruebas de ControladorSeguridad:")
    token = controlador.autenticar_usuario("admin@sistema.com", "password123")
    print(f"   Token generado: {token[:16]}...")
    token_valido = controlador.verificar_token(token)
    print(f"   Token válido: {token_valido}")
    
    # Pruebas de BalanceadorCarga
    print("\n6. Pruebas de BalanceadorCarga:")
    balanceador.registrar_nodo(1, "PYRONAME:sistema.nodo")
    nodo_seleccionado = balanceador.seleccionar_nodo()
    print(f"   Nodo seleccionado: {nodo_seleccionado}")
    estado_nodos = balanceador.obtener_estado_nodos()
    print(f"   Estado de nodos: {estado_nodos}")
    
    print("\n=== Pruebas completadas ===")

if __name__ == "__main__":
    main()
