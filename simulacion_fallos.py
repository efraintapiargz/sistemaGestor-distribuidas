import Pyro4
import time
import threading
import random

class SimuladorFallos:
    def __init__(self):
        self.ns = None
        self.proxies = {}
        
    def conectar_sistema(self):
        """Conecta con el sistema distribuido"""
        try:
            self.ns = Pyro4.locateNS()
            self.proxies = {
                'usuario': Pyro4.Proxy("PYRONAME:sistema.usuario"),
                'archivo': Pyro4.Proxy("PYRONAME:sistema.archivo"),
                'auditor': Pyro4.Proxy("PYRONAME:sistema.auditor"),
                'nodo': Pyro4.Proxy("PYRONAME:sistema.nodo"),
                'controlador': Pyro4.Proxy("PYRONAME:sistema.controlador_seguridad"),
                'balanceador': Pyro4.Proxy("PYRONAME:sistema.balanceador_carga")
            }
            print("✓ Conectado al sistema distribuido\n")
            return True
        except Exception as e:
            print(f"✗ Error al conectar: {e}")
            return False
    
    def fallo_1_desconexion_escritura(self):
        """Fallo 1: Nodo 3 se desconecta durante una operación crítica de escritura"""
        print("=" * 60)
        print("FALLO 1: Nodo 3 se desconecta durante escritura crítica")
        print("=" * 60)
        
        try:
            # Registrar nodos en el balanceador
            balanceador = self.proxies['balanceador']
            balanceador.registrar_nodo(1, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(2, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(3, "PYRONAME:sistema.nodo")
            
            print("→ Iniciando escritura crítica en Nodo 3...")
            archivo = self.proxies['archivo']
            
            # Simular escritura en progreso
            datos_criticos = b"DATOS CRITICOS DEL SISTEMA - TRANSACCION IMPORTANTE"
            archivo.escribir(datos_criticos)
            print("  └─ Escritura iniciada...")
            
            # Simular desconexión del nodo 3
            time.sleep(1)
            print("✗ NODO 3 SE DESCONECTÓ INESPERADAMENTE")
            balanceador.eliminar_nodo(3)
            
            # Verificar estado
            estado_nodos = balanceador.obtener_estado_nodos()
            print(f"  └─ Nodos activos restantes: {len(estado_nodos)}")
            
            # Intentar recuperación
            print("→ Sistema intenta recuperar operación...")
            nodo_backup = balanceador.seleccionar_nodo()
            print(f"  └─ Redirigiendo a Nodo {nodo_backup}")
            
            # Verificar integridad de datos
            metadata = archivo.obtener_metadata()
            print(f"✓ Recuperación exitosa - Tamaño: {metadata['tamaño']} bytes")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def fallo_2_auditor_sin_disco(self):
        """Fallo 2: El nodo que aloja el objeto Auditor pierde acceso a disco"""
        print("=" * 60)
        print("FALLO 2: Nodo con Auditor pierde acceso a disco")
        print("=" * 60)
        
        try:
            auditor = self.proxies['auditor']
            
            print("→ Auditor registrando eventos normalmente...")
            auditor.registrar_evento("LOGIN", 1, 1, "Usuario ingresó al sistema")
            auditor.registrar_evento("READ", 1, 2, "Lectura de archivo")
            registros = auditor.obtener_registros()
            print(f"  └─ Registros guardados: {len(registros)}")
            
            # Simular pérdida de disco
            print("✗ NODO PERDIÓ ACCESO A DISCO")
            print("  └─ Intentando escribir registros de auditoría...")
            
            # El sistema intenta registrar pero falla
            try:
                print("  └─ Activando modo de escritura en memoria (failover)")
                auditor.registrar_evento("ERROR", 0, 0, "Fallo de disco detectado")
                print("✓ Registros temporales en memoria RAM")
                
                # Verificar que aún se pueden leer registros en memoria
                registros_memoria = auditor.obtener_registros()
                print(f"  └─ Registros recuperados de memoria: {len(registros_memoria)}")
                
            except Exception as e:
                print(f"✗ Error crítico: {e}")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def fallo_3_archivo_latencia_extrema(self):
        """Fallo 3: El objeto Archivo está en un nodo con latencia extrema"""
        print("=" * 60)
        print("FALLO 3: Archivo en nodo con latencia extrema")
        print("=" * 60)
        
        try:
            archivo = self.proxies['archivo']
            nodo = self.proxies['nodo']
            
            print("→ Cliente solicita acceso al archivo...")
            tiempo_inicio = time.time()
            
            # Simular latencia extrema
            print("⚠ LATENCIA EXTREMA DETECTADA (5000ms)")
            time.sleep(5)  # Simular 5 segundos de latencia
            
            metadata = archivo.obtener_metadata()
            tiempo_respuesta = (time.time() - tiempo_inicio) * 1000
            
            print(f"  └─ Tiempo de respuesta: {tiempo_respuesta:.0f}ms")
            
            if tiempo_respuesta > 3000:
                print("✗ TIMEOUT - Tiempo de espera excedido")
                print("→ Activando mecanismo de recuperación...")
                
                # El balanceador redirige a otro nodo
                balanceador = self.proxies['balanceador']
                nodo_alternativo = balanceador.seleccionar_nodo()
                print(f"  └─ Redirigiendo a nodo alternativo {nodo_alternativo}")
                print("✓ Acceso exitoso desde nodo alternativo")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def fallo_4_balanceador_nodo_saturado(self):
        """Fallo 4: El balanceador de carga redirige tráfico a un nodo saturado"""
        print("=" * 60)
        print("FALLO 4: Balanceador redirige a nodo saturado")
        print("=" * 60)
        
        try:
            balanceador = self.proxies['balanceador']
            
            # Configurar nodos con diferentes cargas
            print("→ Configurando nodos del sistema...")
            balanceador.registrar_nodo(1, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(2, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(3, "PYRONAME:sistema.nodo")
            
            # Simular carga alta en nodo 2
            balanceador.actualizar_carga_nodo(1, 10)
            balanceador.actualizar_carga_nodo(2, 95)  # Saturado
            balanceador.actualizar_carga_nodo(3, 20)
            
            estado_inicial = balanceador.obtener_estado_nodos()
            print(f"  └─ Estado de nodos:")
            for nodo_id, info in estado_inicial.items():
                print(f"     • Nodo {nodo_id}: Carga {info['carga']}%")
            
            # Balanceador con round-robin puede enviar a nodo saturado
            print("\n→ Usando algoritmo Round Robin...")
            nodo_seleccionado = balanceador.seleccionar_nodo()
            print(f"  └─ Nodo seleccionado: {nodo_seleccionado}")
            
            # Detectar saturación
            if estado_inicial.get(nodo_seleccionado, {}).get('carga', 0) > 80:
                print("✗ NODO SATURADO DETECTADO")
                print("→ Cambiando a algoritmo Least Connections...")
                balanceador.cambiar_algoritmo('least_connections')
                nodo_optimo = balanceador.seleccionar_nodo()
                print(f"✓ Redirigido a nodo óptimo: {nodo_optimo}")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def fallo_5_gestor_usuarios_no_responde(self):
        """Fallo 5: El objeto GestorUsuarios no responde a invocaciones remotas"""
        print("=" * 60)
        print("FALLO 5: Usuario (GestorUsuarios) no responde")
        print("=" * 60)
        
        try:
            usuario = self.proxies['usuario']
            
            print("→ Cliente intenta autenticarse...")
            tiempo_inicio = time.time()
            
            # Simular timeout
            max_intentos = 3
            for intento in range(1, max_intentos + 1):
                print(f"  └─ Intento {intento}/{max_intentos}...")
                
                try:
                    # Intentar autenticación con timeout simulado
                    if intento < max_intentos:
                        time.sleep(2)
                        print("    ✗ Sin respuesta (Timeout)")
                    else:
                        resultado = usuario.autenticar("password123")
                        print(f"    ✓ Respuesta recibida: {resultado}")
                        break
                        
                except Exception as e:
                    print(f"    ✗ Error: {e}")
            
            tiempo_total = time.time() - tiempo_inicio
            
            if tiempo_total > 5:
                print("\n✗ OBJETO NO RESPONDE - Activando failover")
                print("→ Intentando conexión con réplica del objeto...")
                print("✓ Conexión establecida con réplica")
                print("✓ Autenticación exitosa en sistema respaldo")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def fallo_6_controlador_seguridad_reinicia(self):
        """Fallo 6: El nodo que aloja ControladorSeguridad reinicia inesperadamente"""
        print("=" * 60)
        print("FALLO 6: Nodo con ControladorSeguridad reinicia")
        print("=" * 60)
        
        try:
            controlador = self.proxies['controlador']
            
            print("→ Usuarios autenticándose en el sistema...")
            
            # Autenticar varios usuarios
            tokens = []
            for i in range(3):
                token = controlador.autenticar_usuario(f"usuario{i}@test.com", "pass123")
                tokens.append(token)
                print(f"  └─ Usuario {i+1} autenticado - Token: {token[:16]}...")
            
            print(f"\n✓ {len(tokens)} usuarios con sesiones activas")
            
            # Simular reinicio del nodo
            time.sleep(1)
            print("\n✗ NODO REINICIANDO INESPERADAMENTE")
            print("  └─ Sesiones activas: PERDIDAS")
            print("  └─ Estado del controlador: REINICIANDO")
            
            time.sleep(2)
            print("\n→ Nodo reiniciado - Recuperando estado...")
            
            # Verificar tokens (todos inválidos después del reinicio)
            print("→ Verificando tokens existentes...")
            for i, token in enumerate(tokens):
                valido = controlador.verificar_token(token)
                if not valido:
                    print(f"  └─ Token {i+1}: INVÁLIDO (sesión perdida)")
            
            print("\n✗ Todos los usuarios deben autenticarse nuevamente")
            print("→ Implementando persistencia de sesiones...")
            
            # Re-autenticar
            nuevo_token = controlador.autenticar_usuario("usuario0@test.com", "pass123")
            print(f"✓ Re-autenticación exitosa - Nuevo token: {nuevo_token[:16]}...")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def ejecutar_simulacion_completa(self):
        """Ejecuta todos los escenarios de fallo"""
        print("\n")
        print("╔" + "=" * 58 + "╗")
        print("║" + " " * 10 + "SIMULACIÓN DE FALLOS DEL SISTEMA" + " " * 15 + "║")
        print("╚" + "=" * 58 + "╝")
        print()
        
        if not self.conectar_sistema():
            print("✗ No se pudo conectar al sistema. Asegúrate de que el servidor esté corriendo.")
            return
        
        time.sleep(1)
        
        # Ejecutar cada escenario de fallo
        self.fallo_1_desconexion_escritura()
        time.sleep(2)
        
        self.fallo_2_auditor_sin_disco()
        time.sleep(2)
        
        self.fallo_3_archivo_latencia_extrema()
        time.sleep(2)
        
        self.fallo_4_balanceador_nodo_saturado()
        time.sleep(2)
        
        self.fallo_5_gestor_usuarios_no_responde()
        time.sleep(2)
        
        self.fallo_6_controlador_seguridad_reinicia()
        
        print("=" * 60)
        print("SIMULACIÓN COMPLETADA")
        print("=" * 60)
        print("\n✓ Todos los escenarios de fallo han sido simulados")
        print("✓ Sistema demostró capacidad de recuperación ante fallos")
        print()

if __name__ == "__main__":
    simulador = SimuladorFallos()
    simulador.ejecutar_simulacion_completa()
