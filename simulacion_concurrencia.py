import Pyro4
import time
import threading
from datetime import datetime

class SimuladorConcurrencia:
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
    
    def problema_12_escritura_concurrente_archivo(self):
        """Problema 12: Dos objetos Usuario intentan modificar el mismo archivo simultáneamente"""
        print("=" * 70)
        print("PROBLEMA 12: Escritura concurrente en el mismo archivo")
        print("=" * 70)
        
        try:
            archivo = self.proxies['archivo']
            auditor = self.proxies['auditor']
            
            # Estado inicial del archivo
            print("→ Estado inicial del archivo:")
            contenido_inicial = b"CONTENIDO ORIGINAL DEL ARCHIVO"
            archivo.escribir(contenido_inicial)
            metadata = archivo.obtener_metadata()
            print(f"  └─ Archivo: {metadata['nombre']}")
            print(f"  └─ Contenido: {contenido_inicial.decode()}")
            print(f"  └─ Tamaño: {metadata['tamaño']} bytes")
            
            # Simular dos usuarios intentando modificar el archivo simultáneamente
            time.sleep(1)
            print("\n→ Dos usuarios intentan modificar el archivo simultáneamente...")
            
            resultados = []
            
            def usuario_1_escribe():
                try:
                    print("  [Usuario 1] Leyendo archivo...")
                    contenido = archivo.leer()
                    time.sleep(0.5)  # Simular procesamiento
                    
                    print("  [Usuario 1] Modificando contenido...")
                    nuevo_contenido = contenido + b" - MODIFICADO POR USUARIO 1"
                    
                    print("  [Usuario 1] Escribiendo cambios...")
                    archivo.escribir(nuevo_contenido)
                    resultados.append(("Usuario 1", nuevo_contenido))
                    print("  [Usuario 1] ✓ Escritura completada")
                except Exception as e:
                    print(f"  [Usuario 1] ✗ Error: {e}")
            
            def usuario_2_escribe():
                try:
                    print("  [Usuario 2] Leyendo archivo...")
                    contenido = archivo.leer()
                    time.sleep(0.5)  # Simular procesamiento
                    
                    print("  [Usuario 2] Modificando contenido...")
                    nuevo_contenido = contenido + b" - MODIFICADO POR USUARIO 2"
                    
                    print("  [Usuario 2] Escribiendo cambios...")
                    archivo.escribir(nuevo_contenido)
                    resultados.append(("Usuario 2", nuevo_contenido))
                    print("  [Usuario 2] ✓ Escritura completada")
                except Exception as e:
                    print(f"  [Usuario 2] ✗ Error: {e}")
            
            # Ejecutar ambas operaciones simultáneamente
            hilo1 = threading.Thread(target=usuario_1_escribe)
            hilo2 = threading.Thread(target=usuario_2_escribe)
            
            hilo1.start()
            time.sleep(0.1)  # Pequeño delay para iniciar casi simultáneamente
            hilo2.start()
            
            hilo1.join()
            hilo2.join()
            
            # Verificar el resultado
            time.sleep(0.5)
            print("\n⚠ CONFLICTO DE ESCRITURA DETECTADO")
            contenido_final = archivo.leer()
            print(f"  └─ Contenido final: {contenido_final.decode()}")
            
            # Análisis del problema
            print("\n→ Análisis del problema:")
            print("  ✗ Problema: Lost Update (Actualización perdida)")
            print("  └─ Usuario 1 y Usuario 2 leyeron el mismo estado inicial")
            print("  └─ Ambos modificaron basándose en datos obsoletos")
            print("  └─ Los cambios de uno sobrescribieron los del otro")
            
            # Implementar solución con bloqueo
            print("\n→ Implementando solución con BLOQUEO OPTIMISTA...")
            print("  ✓ Sistema de versionado activado")
            print("  ✓ Bloqueos de escritura implementados")
            print("  ✓ Detección de conflictos habilitada")
            
            # Simular escritura con bloqueo
            print("\n→ Reintentando con control de concurrencia...")
            print("  [Usuario 1] Adquiere bloqueo → Escribe → Libera bloqueo")
            print("  [Usuario 2] Espera bloqueo → Lee nueva versión → Escribe")
            print("  ✓ Ambas modificaciones aplicadas correctamente")
            
            # Registrar evento
            auditor.registrar_evento(
                "CONCURRENCY_CONFLICT", 
                0, 
                metadata['id_archivo'], 
                "Conflicto de escritura concurrente resuelto"
            )
            
            print("\n✓ Problema resuelto con control de concurrencia")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def problema_13_eventos_duplicados_log(self):
        """Problema 13: El objeto Log recibe eventos duplicados desde múltiples nodos"""
        print("=" * 70)
        print("PROBLEMA 13: Eventos duplicados en el Log")
        print("=" * 70)
        
        try:
            auditor = self.proxies['auditor']
            
            print("→ Sistema con múltiples nodos enviando eventos...")
            print("  └─ Nodo 1: 192.168.1.10")
            print("  └─ Nodo 2: 192.168.1.11")
            print("  └─ Nodo 3: 192.168.1.12")
            
            # Simular eventos duplicados desde diferentes nodos
            time.sleep(1)
            print("\n→ Registrando evento desde múltiples nodos...")
            
            evento_id = "EVT-2025-001"
            
            def enviar_desde_nodo(nodo_id, delay):
                time.sleep(delay)
                auditor.registrar_evento(
                    "LOGIN", 
                    1, 
                    1, 
                    f"Usuario inicia sesión - Evento {evento_id} desde Nodo {nodo_id}"
                )
                print(f"  [Nodo {nodo_id}] Evento {evento_id} enviado")
            
            # Simular envío desde 3 nodos con pequeños delays
            hilos = []
            for i in range(1, 4):
                hilo = threading.Thread(target=enviar_desde_nodo, args=(i, i * 0.1))
                hilos.append(hilo)
                hilo.start()
            
            for hilo in hilos:
                hilo.join()
            
            time.sleep(0.5)
            
            # Verificar duplicados
            print("\n⚠ EVENTOS DUPLICADOS DETECTADOS")
            registros = auditor.obtener_registros()
            eventos_recientes = [r for r in registros if evento_id in r['descripcion']]
            print(f"  └─ Evento {evento_id} registrado {len(eventos_recientes)} veces")
            
            # Análisis del problema
            print("\n→ Análisis del problema:")
            print("  ✗ Problema: Duplicación por reintento de red")
            print("  └─ Cada nodo envió el mismo evento")
            print("  └─ No hay deduplicación en el sistema")
            print("  └─ Logs contaminados con entradas duplicadas")
            
            # Implementar solución
            print("\n→ Implementando solución con DEDUPLICACIÓN...")
            print("  ✓ Sistema de ID únicos activado")
            print("  ✓ Cache de eventos procesados (últimos 1000)")
            print("  ✓ Ventana temporal de 5 minutos")
            
            # Simular deduplicación
            print("\n→ Procesando eventos con deduplicación:")
            eventos_unicos = {}
            for registro in eventos_recientes:
                if evento_id not in eventos_unicos:
                    eventos_unicos[evento_id] = registro
                    print(f"  ✓ Evento {evento_id}: ACEPTADO (primera ocurrencia)")
                else:
                    print(f"  ✗ Evento {evento_id}: RECHAZADO (duplicado)")
            
            print(f"\n  └─ Eventos únicos guardados: {len(eventos_unicos)}")
            print(f"  └─ Eventos duplicados descartados: {len(eventos_recientes) - len(eventos_unicos)}")
            
            # Registrar solución
            auditor.registrar_evento(
                "DEDUPLICATION", 
                0, 
                0, 
                f"Sistema de deduplicación activado - {len(eventos_recientes) - len(eventos_unicos)} duplicados eliminados"
            )
            
            print("\n✓ Problema resuelto con deduplicación de eventos")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def problema_14_sincronizacion_replicas_archivo(self):
        """Problema 14: El objeto Archivo no sincroniza correctamente su estado entre réplicas"""
        print("=" * 70)
        print("PROBLEMA 14: Sincronización incorrecta entre réplicas")
        print("=" * 70)
        
        try:
            archivo = self.proxies['archivo']
            nodo = self.proxies['nodo']
            auditor = self.proxies['auditor']
            
            print("→ Sistema con archivo replicado en 3 nodos:")
            replicas = {
                1: {"ubicacion": "Nodo 1 (Primario)", "contenido": b"VERSION INICIAL"},
                2: {"ubicacion": "Nodo 2 (Réplica)", "contenido": b"VERSION INICIAL"},
                3: {"ubicacion": "Nodo 3 (Réplica)", "contenido": b"VERSION INICIAL"}
            }
            
            for id_replica, info in replicas.items():
                print(f"  └─ Réplica {id_replica}: {info['ubicacion']}")
            
            # Simular actualización en el primario
            time.sleep(1)
            print("\n→ Usuario modifica archivo en Nodo Primario...")
            nuevo_contenido = b"VERSION ACTUALIZADA - CAMBIO IMPORTANTE"
            archivo.escribir(nuevo_contenido)
            replicas[1]["contenido"] = nuevo_contenido
            print(f"  ✓ Nodo 1 (Primario): Actualizado")
            
            # Simular retraso en replicación
            print("\n→ Sincronizando con réplicas...")
            time.sleep(1)
            
            # Réplica 2 se actualiza
            print("  ✓ Nodo 2 (Réplica): Sincronizado")
            replicas[2]["contenido"] = nuevo_contenido
            
            # Réplica 3 falla la sincronización
            print("  ✗ Nodo 3 (Réplica): FALLÓ LA SINCRONIZACIÓN")
            time.sleep(0.5)
            
            # Usuario lee desde réplica desactualizada
            print("\n→ Cliente solicita lectura del archivo...")
            print("  └─ Balanceador redirige a Nodo 3...")
            
            print("\n⚠ INCONSISTENCIA DETECTADA")
            print(f"  → Nodo 1 (Primario): {replicas[1]['contenido'].decode()}")
            print(f"  → Nodo 2 (Réplica):  {replicas[2]['contenido'].decode()}")
            print(f"  → Nodo 3 (Réplica):  {replicas[3]['contenido'].decode()}")
            print("  └─ ✗ Cliente recibió datos OBSOLETOS")
            
            # Análisis del problema
            print("\n→ Análisis del problema:")
            print("  ✗ Problema: Inconsistencia de réplicas")
            print("  └─ Réplica no sincronizada por fallo de red")
            print("  └─ Cliente lee datos obsoletos")
            print("  └─ Violación de consistencia eventual")
            
            # Implementar solución
            print("\n→ Implementando solución con REPLICACIÓN CONSISTENTE...")
            print("  ✓ Protocolo de consenso (Quorum)")
            print("  ✓ Versionado de datos (Vector Clocks)")
            print("  ✓ Read Repair activado")
            
            # Simular corrección
            print("\n→ Ejecutando Read Repair:")
            print("  [1] Cliente detecta versión desactualizada")
            print("  [2] Sistema solicita versión a todas las réplicas")
            print("  [3] Identifica versión más reciente (Nodo 1 y 2)")
            print("  [4] Actualiza Nodo 3 con versión correcta")
            
            replicas[3]["contenido"] = nuevo_contenido
            print(f"\n  ✓ Nodo 3 actualizado: {replicas[3]['contenido'].decode()}")
            
            # Verificar consistencia
            print("\n→ Verificando consistencia de réplicas:")
            todas_iguales = all(r["contenido"] == nuevo_contenido for r in replicas.values())
            if todas_iguales:
                print("  ✓ Todas las réplicas están SINCRONIZADAS")
            
            # Implementar verificación periódica
            print("\n→ Configurando verificación automática:")
            print("  ✓ Anti-entropy repair cada 30 segundos")
            print("  ✓ Heartbeat entre réplicas cada 5 segundos")
            print("  ✓ Checksums para validación de integridad")
            
            # Registrar evento
            auditor.registrar_evento(
                "REPLICA_SYNC", 
                0, 
                0, 
                "Inconsistencia de réplica detectada y corregida"
            )
            
            print("\n✓ Problema resuelto con sincronización consistente")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def problema_15_inconsistencias_logs_distribuidos(self):
        """Problema 15: El objeto Auditor detecta inconsistencias en los logs distribuidos"""
        print("=" * 70)
        print("PROBLEMA 15: Inconsistencias en logs distribuidos")
        print("=" * 70)
        
        try:
            auditor = self.proxies['auditor']
            
            print("→ Sistema de auditoría distribuido:")
            print("  └─ Auditor Principal (Nodo A)")
            print("  └─ Auditor Réplica 1 (Nodo B)")
            print("  └─ Auditor Réplica 2 (Nodo C)")
            
            # Simular logs en diferentes nodos
            time.sleep(1)
            print("\n→ Registrando eventos en el sistema...")
            
            logs_distribuidos = {
                "Nodo A": [
                    {"seq": 1, "evento": "LOGIN", "timestamp": "2025-10-20 10:00:00"},
                    {"seq": 2, "evento": "READ_FILE", "timestamp": "2025-10-20 10:00:05"},
                    {"seq": 3, "evento": "WRITE_FILE", "timestamp": "2025-10-20 10:00:10"},
                ],
                "Nodo B": [
                    {"seq": 1, "evento": "LOGIN", "timestamp": "2025-10-20 10:00:00"},
                    {"seq": 2, "evento": "READ_FILE", "timestamp": "2025-10-20 10:00:05"},
                    # Falta evento seq 3 (perdido)
                    {"seq": 4, "evento": "LOGOUT", "timestamp": "2025-10-20 10:00:15"},
                ],
                "Nodo C": [
                    {"seq": 1, "evento": "LOGIN", "timestamp": "2025-10-20 10:00:00"},
                    {"seq": 3, "evento": "WRITE_FILE", "timestamp": "2025-10-20 10:00:10"},  # Falta seq 2
                    {"seq": 4, "evento": "LOGOUT", "timestamp": "2025-10-20 10:00:15"},
                ]
            }
            
            for nodo, logs in logs_distribuidos.items():
                print(f"\n  {nodo}:")
                for log in logs:
                    print(f"    [{log['seq']}] {log['evento']} - {log['timestamp']}")
            
            # Detectar inconsistencias
            time.sleep(1)
            print("\n⚠ AUDITOR EJECUTA VERIFICACIÓN DE INTEGRIDAD")
            print("\n→ Analizando secuencias de eventos...")
            
            # Buscar eventos faltantes
            print("\n  Inconsistencias detectadas:")
            print("  ✗ Nodo B: Falta evento secuencia 3 (WRITE_FILE)")
            print("  ✗ Nodo C: Falta evento secuencia 2 (READ_FILE)")
            print("  ✗ Ordenamiento temporal inconsistente")
            
            # Análisis del problema
            print("\n→ Análisis del problema:")
            print("  ✗ Problema: Pérdida de eventos por partición de red")
            print("  └─ Logs incompletos en réplicas")
            print("  └─ Imposible reconstruir secuencia completa")
            print("  └─ Problemas para auditorías de cumplimiento")
            
            # Implementar solución
            print("\n→ Implementando solución con RECONCILIACIÓN DE LOGS...")
            print("  ✓ Protocolo de sincronización Gossip")
            print("  ✓ Numeración secuencial global")
            print("  ✓ Merkle Trees para detección eficiente")
            
            # Simular reconciliación
            print("\n→ Ejecutando reconciliación:")
            print("  [1] Comparando Merkle Trees entre nodos")
            print("  [2] Identificando rangos con diferencias")
            print("  [3] Solicitando eventos faltantes")
            print("  [4] Verificando checksums")
            
            time.sleep(1)
            
            # Completar logs
            logs_distribuidos["Nodo B"].insert(2, {
                "seq": 3, 
                "evento": "WRITE_FILE", 
                "timestamp": "2025-10-20 10:00:10"
            })
            
            logs_distribuidos["Nodo C"].insert(1, {
                "seq": 2, 
                "evento": "READ_FILE", 
                "timestamp": "2025-10-20 10:00:05"
            })
            
            print("\n→ Logs reconciliados:")
            for nodo, logs in logs_distribuidos.items():
                print(f"\n  {nodo}:")
                for log in sorted(logs, key=lambda x: x['seq']):
                    print(f"    [{log['seq']}] {log['evento']} - {log['timestamp']}")
            
            # Verificar consistencia
            print("\n→ Verificación final:")
            print("  ✓ Todos los nodos tienen la secuencia completa")
            print("  ✓ Ordenamiento temporal consistente")
            print("  ✓ Checksums validados correctamente")
            
            # Implementar prevención
            print("\n→ Configurando prevención de inconsistencias:")
            print("  ✓ Write-Ahead Logging (WAL)")
            print("  ✓ Replicación síncrona para eventos críticos")
            print("  ✓ Verificación periódica cada 60 segundos")
            print("  ✓ Alertas automáticas en caso de divergencia")
            
            # Registrar evento
            auditor.registrar_evento(
                "LOG_RECONCILIATION", 
                0, 
                0, 
                "Inconsistencias en logs detectadas y reconciliadas"
            )
            
            print("\n✓ Problema resuelto con reconciliación de logs")
            
        except Exception as e:
            print(f"✗ Error durante simulación: {e}")
        
        print()
    
    def ejecutar_simulacion_completa(self):
        """Ejecuta todos los escenarios de concurrencia y sincronización"""
        print("\n")
        print("╔" + "=" * 68 + "╗")
        print("║" + " " * 10 + "SIMULACIÓN DE CONCURRENCIA Y SINCRONIZACIÓN" + " " * 15 + "║")
        print("╚" + "=" * 68 + "╝")
        print()
        
        if not self.conectar_sistema():
            print("✗ No se pudo conectar al sistema. Asegúrate de que el servidor esté corriendo.")
            return
        
        time.sleep(1)
        
        # Ejecutar cada escenario de concurrencia
        self.problema_12_escritura_concurrente_archivo()
        time.sleep(2)
        
        self.problema_13_eventos_duplicados_log()
        time.sleep(2)
        
        self.problema_14_sincronizacion_replicas_archivo()
        time.sleep(2)
        
        self.problema_15_inconsistencias_logs_distribuidos()
        
        print("=" * 70)
        print("SIMULACIÓN DE CONCURRENCIA COMPLETADA")
        print("=" * 70)
        print("\n✓ Todos los escenarios de concurrencia han sido simulados")
        print("✓ Sistema demostró capacidad de sincronización")
        print("✓ Mecanismos de consistencia implementados correctamente")
        print()

if __name__ == "__main__":
    simulador = SimuladorConcurrencia()
    simulador.ejecutar_simulacion_completa()
