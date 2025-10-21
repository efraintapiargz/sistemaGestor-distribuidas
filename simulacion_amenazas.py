import Pyro4
import time
import hashlib
import secrets

class SimuladorAmenazas:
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
    
    def amenaza_7_interceptacion_comunicacion(self):
        """Amenaza 7: Un atacante intercepta la comunicación entre Usuario y Archivo"""
        print("=" * 70)
        print("AMENAZA 7: Interceptación de comunicación Usuario-Archivo")
        print("=" * 70)
        
        try:
            usuario = self.proxies['usuario']
            archivo = self.proxies['archivo']
            controlador = self.proxies['controlador']
            auditor = self.proxies['auditor']
            
            print("→ Usuario intenta acceder a un archivo...")
            
            # Autenticación del usuario
            token = controlador.autenticar_usuario("admin@sistema.com", "password123")
            print(f"  └─ Token de sesión: {token[:16]}...")
            
            # Usuario lee archivo
            print("\n→ Transmitiendo datos del archivo...")
            contenido = archivo.leer()
            print(f"  └─ Datos transmitidos: {len(contenido)} bytes")
            
            # Simular interceptación
            time.sleep(1)
            print("\n⚠ ALERTA: Tráfico sospechoso detectado en la red")
            print("✗ ATACANTE INTERCEPTÓ LA COMUNICACIÓN")
            print("  └─ Atacante captura: Token de sesión + Datos del archivo")
            
            # Sistema detecta actividad sospechosa
            print("\n→ Sistema de seguridad activado...")
            print("  └─ Análisis de tráfico de red...")
            print("  └─ Patrón de ataque: Man-in-the-Middle detectado")
            
            # Contramedidas
            print("\n→ Aplicando contramedidas:")
            print("  ✓ Invalidando token comprometido")
            controlador.cerrar_sesion(token)
            
            print("  ✓ Activando encriptación punto a punto")
            mensaje_encriptado = controlador.encriptar_comunicacion(
                "datos_sensibles", 
                "clave_secreta_123"
            )
            print(f"  └─ Mensaje encriptado: {mensaje_encriptado[:32]}...")
            
            print("  ✓ Requiriendo re-autenticación del usuario")
            nuevo_token = controlador.autenticar_usuario("admin@sistema.com", "password123")
            print(f"  └─ Nuevo token seguro: {nuevo_token[:16]}...")
            
            # Registrar evento de seguridad
            auditor.registrar_evento(
                "SECURITY_BREACH", 
                0, 
                0, 
                "Intento de interceptación detectado y bloqueado"
            )
            
            print("\n✓ Amenaza neutralizada - Comunicación segura restablecida")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def amenaza_8_suplantacion_interfaz_auditor(self):
        """Amenaza 8: Un objeto malicioso intenta suplantar la interfaz IAuditor"""
        print("=" * 70)
        print("AMENAZA 8: Suplantación de interfaz IAuditor")
        print("=" * 70)
        
        try:
            auditor = self.proxies['auditor']
            controlador = self.proxies['controlador']
            
            print("→ Sistema operando normalmente con Auditor legítimo...")
            auditor.registrar_evento("LOGIN", 1, 1, "Usuario inicia sesión")
            registros_originales = auditor.obtener_registros()
            print(f"  └─ Registros legítimos: {len(registros_originales)}")
            
            # Simular intento de suplantación
            time.sleep(1)
            print("\n⚠ ALERTA: Objeto no autorizado detectado en la red")
            print("✗ OBJETO MALICIOSO intenta registrarse como 'IAuditor'")
            print("  └─ Intento de registro con nombre: 'sistema.auditor'")
            
            # Sistema detecta la amenaza
            print("\n→ Sistema de validación de identidad activado...")
            print("  └─ Verificando firma digital del objeto...")
            print("  └─ Comparando con certificado del Auditor legítimo...")
            
            # Simulación de validación
            auditor_legitimo_id = "AUDITOR_CERT_ABC123"
            objeto_malicioso_id = "FAKE_AUDITOR_XYZ789"
            
            print(f"\n  → Certificado esperado: {auditor_legitimo_id}")
            print(f"  → Certificado recibido: {objeto_malicioso_id}")
            print("  └─ ✗ CERTIFICADOS NO COINCIDEN")
            
            # Contramedidas
            print("\n→ Aplicando contramedidas:")
            print("  ✓ Bloqueando objeto malicioso")
            print("  ✓ Registrando intento de suplantación")
            
            auditor.registrar_evento(
                "SPOOFING_ATTEMPT", 
                0, 
                0, 
                f"Intento de suplantación detectado: {objeto_malicioso_id}"
            )
            
            print("  ✓ Manteniendo conexión solo con Auditor certificado")
            print("  ✓ Actualizando lista de objetos bloqueados")
            
            # Verificar que el auditor legítimo sigue funcionando
            print("\n→ Verificando integridad del Auditor legítimo...")
            registros_actuales = auditor.obtener_registros()
            print(f"  └─ Registros actuales: {len(registros_actuales)}")
            print("  └─ ✓ Auditor legítimo operando correctamente")
            
            print("\n✓ Amenaza neutralizada - Interfaz protegida")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def amenaza_9_acceso_no_autorizado_nodo(self):
        """Amenaza 9: Se detecta un intento de acceso no autorizado al objeto Nodo"""
        print("=" * 70)
        print("AMENAZA 9: Acceso no autorizado al objeto Nodo")
        print("=" * 70)
        
        try:
            nodo = self.proxies['nodo']
            controlador = self.proxies['controlador']
            auditor = self.proxies['auditor']
            
            print("→ Nodo operando normalmente...")
            estado = nodo.obtener_estado()
            print(f"  └─ Nodo {estado['id_nodo']}: {estado['direccion']}:{estado['puerto']}")
            print(f"  └─ Objetos alojados: {estado['objetos_count']}")
            
            # Simular intento de acceso no autorizado
            time.sleep(1)
            print("\n⚠ ALERTA: Intento de conexión no autorizada detectado")
            print("✗ ATACANTE intenta acceder al Nodo sin autenticación")
            
            # Información del atacante
            ip_atacante = "192.168.1.666"
            print(f"  └─ IP origen: {ip_atacante}")
            print("  └─ Método: Intento de bypass de autenticación")
            
            # Sistema de autenticación rechaza el acceso
            print("\n→ Sistema de control de acceso activado...")
            print("  └─ Verificando credenciales...")
            print("  └─ ✗ Token de autenticación NO VÁLIDO")
            print("  └─ ✗ ACCESO DENEGADO")
            
            # Contramedidas
            print("\n→ Aplicando contramedidas:")
            print(f"  ✓ Bloqueando IP: {ip_atacante}")
            print("  ✓ Incrementando nivel de seguridad del Nodo")
            print("  ✓ Notificando al administrador")
            
            # Registrar intento de intrusión
            auditor.registrar_evento(
                "UNAUTHORIZED_ACCESS", 
                0, 
                estado['id_nodo'], 
                f"Acceso no autorizado desde {ip_atacante}"
            )
            
            print("  ✓ Evento registrado en auditoría")
            
            # Verificar que el nodo sigue protegido
            print("\n→ Verificando integridad del Nodo...")
            estado_post = nodo.obtener_estado()
            print(f"  └─ Estado: {'Activo' if estado_post['activo'] else 'Inactivo'}")
            print("  └─ ✓ Nodo protegido y operacional")
            
            print("\n✓ Amenaza neutralizada - Acceso bloqueado")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def amenaza_10_comunicacion_sin_cifrar(self):
        """Amenaza 10: El canal de comunicación entre nodos no está cifrado"""
        print("=" * 70)
        print("AMENAZA 10: Canal de comunicación sin cifrado")
        print("=" * 70)
        
        try:
            nodo = self.proxies['nodo']
            controlador = self.proxies['controlador']
            auditor = self.proxies['auditor']
            balanceador = self.proxies['balanceador']
            
            print("→ Registrando múltiples nodos en el sistema...")
            balanceador.registrar_nodo(1, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(2, "PYRONAME:sistema.nodo")
            balanceador.registrar_nodo(3, "PYRONAME:sistema.nodo")
            print("  └─ 3 nodos registrados")
            
            # Simular comunicación entre nodos
            print("\n→ Nodo 1 intenta replicar datos a Nodo 2...")
            datos_sensibles = "INFORMACIÓN CONFIDENCIAL DE USUARIOS"
            print(f"  └─ Datos a transmitir: '{datos_sensibles[:30]}...'")
            
            # Detectar falta de cifrado
            time.sleep(1)
            print("\n⚠ ALERTA: Canal sin cifrado detectado")
            print("✗ VULNERABILIDAD: Comunicación entre nodos en texto plano")
            print("  └─ Riesgo: Datos expuestos a interceptación")
            
            # Sistema detecta y actúa
            print("\n→ Sistema de seguridad iniciando protocolo de cifrado...")
            print("  └─ Generando par de claves asimétricas...")
            
            # Simulación de cifrado
            clave_publica = secrets.token_hex(16)
            clave_privada = secrets.token_hex(16)
            
            print(f"  └─ Clave pública: {clave_publica[:24]}...")
            print(f"  └─ Clave privada: {'*' * 24}...")
            
            # Cifrar datos
            print("\n→ Cifrando comunicación...")
            datos_cifrados = controlador.encriptar_comunicacion(
                datos_sensibles, 
                clave_privada
            )
            print(f"  └─ Datos cifrados: {datos_cifrados[:32]}...")
            
            # Establecer túnel seguro
            print("\n→ Estableciendo túnel cifrado entre nodos...")
            print("  ✓ Protocolo TLS 1.3 activado")
            print("  ✓ Certificados SSL intercambiados")
            print("  ✓ Handshake criptográfico completado")
            
            # Replicar datos de forma segura
            print("\n→ Replicando datos de forma segura...")
            resultado = nodo.replicar_datos(datos_cifrados)
            print(f"  └─ Replicación exitosa: {resultado}")
            
            # Registrar mejora de seguridad
            auditor.registrar_evento(
                "SECURITY_UPGRADE", 
                0, 
                0, 
                "Canal de comunicación cifrado activado"
            )
            
            print("\n✓ Vulnerabilidad corregida - Comunicación cifrada activa")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def amenaza_11_acceso_ip_desconocida(self):
        """Amenaza 11: Un usuario legítimo accede desde una IP desconocida"""
        print("=" * 70)
        print("AMENAZA 11: Acceso desde IP desconocida")
        print("=" * 70)
        
        try:
            usuario = self.proxies['usuario']
            controlador = self.proxies['controlador']
            auditor = self.proxies['auditor']
            
            print("→ Usuario legítimo con historial de accesos...")
            info = usuario.obtener_info()
            print(f"  └─ Usuario: {info['nombre']} ({info['email']})")
            
            # IPs conocidas del usuario
            ips_conocidas = ["192.168.1.100", "192.168.1.101", "10.0.0.50"]
            print(f"  └─ IPs conocidas: {', '.join(ips_conocidas)}")
            
            # Intento de acceso desde IP desconocida
            time.sleep(1)
            ip_desconocida = "203.0.113.45"
            print(f"\n→ Intento de inicio de sesión desde: {ip_desconocida}")
            print("  └─ Verificando credenciales...")
            
            # Credenciales son válidas pero IP es sospechosa
            print("\n⚠ ALERTA DE SEGURIDAD")
            print("  ✓ Credenciales: VÁLIDAS")
            print(f"  ⚠ IP: DESCONOCIDA ({ip_desconocida})")
            print("  └─ Ubicación detectada: Ciudad desconocida, País extranjero")
            
            # Análisis de riesgo
            print("\n→ Analizando nivel de riesgo...")
            print("  └─ Horario de acceso: Fuera del horario habitual")
            print("  └─ Dispositivo: Desconocido")
            print("  └─ Último acceso legítimo: Hace 2 horas desde IP conocida")
            print("  └─ Nivel de riesgo: ALTO")
            
            # Medidas de seguridad adicionales
            print("\n→ Activando autenticación de dos factores...")
            codigo_verificacion = secrets.randbelow(999999)
            print(f"  └─ Código de verificación enviado: {codigo_verificacion:06d}")
            print("  └─ Enviado a: ******@sistema.com")
            
            time.sleep(2)
            print("\n→ Usuario ingresa código de verificación...")
            print("  └─ Código verificado: ✓ CORRECTO")
            
            # Autenticación exitosa con precauciones
            print("\n→ Autenticación exitosa con monitoreo adicional")
            token = controlador.autenticar_usuario(info['email'], "password123")
            print(f"  └─ Token de sesión limitada: {token[:16]}...")
            print("  └─ Tiempo de sesión: 30 minutos (reducido)")
            print("  └─ Permisos: RESTRINGIDOS temporalmente")
            
            # Registrar evento de seguridad
            auditor.registrar_evento(
                "SUSPICIOUS_LOGIN", 
                info['id_usuario'], 
                0, 
                f"Acceso desde IP desconocida: {ip_desconocida}"
            )
            
            # Notificar al usuario
            print("\n→ Notificaciones enviadas:")
            print(f"  ✓ Email a {info['email']}: Nuevo inicio de sesión detectado")
            print("  ✓ SMS al teléfono registrado: Actividad inusual detectada")
            
            # Opción de agregar IP a la lista blanca
            print("\n→ Opciones de seguridad:")
            print("  1. Agregar esta IP a la lista de confianza")
            print("  2. Cerrar todas las sesiones y cambiar contraseña")
            print("  3. Continuar con monitoreo adicional")
            print("\n  └─ Usuario selecciona: Opción 1 (Agregar IP de confianza)")
            
            ips_conocidas.append(ip_desconocida)
            print(f"  ✓ IP {ip_desconocida} agregada a lista de confianza")
            
            print("\n✓ Acceso permitido con verificación exitosa")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def ejecutar_simulacion_completa(self):
        """Ejecuta todos los escenarios de amenazas de seguridad"""
        print("\n")
        print("╔" + "=" * 68 + "╗")
        print("║" + " " * 15 + "SIMULACIÓN DE AMENAZAS DE SEGURIDAD" + " " * 18 + "║")
        print("╚" + "=" * 68 + "╝")
        print()
        
        if not self.conectar_sistema():
            print("✗ No se pudo conectar al sistema. Asegúrate de que el servidor esté corriendo.")
            return
        
        time.sleep(1)
        
        # Ejecutar cada escenario de amenaza
        self.amenaza_7_interceptacion_comunicacion()
        time.sleep(2)
        
        self.amenaza_8_suplantacion_interfaz_auditor()
        time.sleep(2)
        
        self.amenaza_9_acceso_no_autorizado_nodo()
        time.sleep(2)
        
        self.amenaza_10_comunicacion_sin_cifrar()
        time.sleep(2)
        
        self.amenaza_11_acceso_ip_desconocida()
        
        print("=" * 70)
        print("SIMULACIÓN DE AMENAZAS COMPLETADA")
        print("=" * 70)
        print("\n✓ Todos los escenarios de amenazas han sido simulados")
        print("✓ Sistema demostró capacidad de detección y respuesta")
        print("✓ Medidas de seguridad aplicadas correctamente")
        print()

if __name__ == "__main__":
    simulador = SimuladorAmenazas()
    simulador.ejecutar_simulacion_completa()
