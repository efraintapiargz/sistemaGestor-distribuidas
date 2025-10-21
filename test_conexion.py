import Pyro4
import time

print("Esperando 2 segundos para asegurar conexión...")
time.sleep(2)

try:
    # Conectar al servidor de nombres
    print("Conectando al servidor de nombres...")
    ns = Pyro4.locateNS()
    print("✓ Conectado al servidor de nombres\n")
    
    # Listar objetos registrados
    print("Objetos registrados en el servidor de nombres:")
    for nombre, uri in ns.list().items():
        print(f"  - {nombre}: {uri}")
    
    print("\n" + "="*60)
    print("Probando conexión con cada objeto:")
    print("="*60 + "\n")
    
    # Probar Usuario
    try:
        print("1. Probando Usuario...")
        usuario = Pyro4.Proxy("PYRONAME:sistema.usuario")
        info = usuario.obtener_info()
        print(f"   ✓ Usuario: {info['nombre']} - {info['email']}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Probar Archivo
    try:
        print("\n2. Probando Archivo...")
        archivo = Pyro4.Proxy("PYRONAME:sistema.archivo")
        metadata = archivo.obtener_metadata()
        print(f"   ✓ Archivo: {metadata['nombre']} - {metadata['tamaño']} bytes")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Probar Auditor
    try:
        print("\n3. Probando Auditor...")
        auditor = Pyro4.Proxy("PYRONAME:sistema.auditor")
        auditor.registrar_evento("TEST", 1, 1, "Prueba de conexión")
        registros = auditor.obtener_registros()
        print(f"   ✓ Auditor: {len(registros)} registros")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Probar Nodo
    try:
        print("\n4. Probando Nodo...")
        nodo = Pyro4.Proxy("PYRONAME:sistema.nodo")
        estado = nodo.obtener_estado()
        print(f"   ✓ Nodo {estado['id_nodo']}: {estado['direccion']}:{estado['puerto']}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Probar ControladorSeguridad
    try:
        print("\n5. Probando ControladorSeguridad...")
        controlador = Pyro4.Proxy("PYRONAME:sistema.controlador_seguridad")
        token = controlador.autenticar_usuario("admin@sistema.com", "password123")
        print(f"   ✓ ControladorSeguridad: Token generado {token[:20]}...")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Probar BalanceadorCarga
    try:
        print("\n6. Probando BalanceadorCarga...")
        balanceador = Pyro4.Proxy("PYRONAME:sistema.balanceador_carga")
        balanceador.registrar_nodo(1, "test")
        estado_nodos = balanceador.obtener_estado_nodos()
        print(f"   ✓ BalanceadorCarga: {len(estado_nodos)} nodos registrados")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n" + "="*60)
    print("✓ Prueba de conexión completada")
    print("="*60)
    
except Exception as e:
    print(f"✗ Error general: {e}")
    import traceback
    traceback.print_exc()
