# Instrucciones de Ejecución - Simulación de Fallos

## Requisitos Previos

1. Python 3.13+ instalado
2. Pyro4 instalado (ya configurado en el entorno virtual)

## Ejecución Rápida

### Opción 1: Usando PowerShell (Recomendado)

```powershell
.\ejecutar_simulacion.ps1
```

Selecciona la opción 5 para ejecutar todo automáticamente.

### Opción 2: Manual

**Paso 1: Iniciar el servidor de nombres Pyro4**
```powershell
.\.venv\Scripts\python.exe -m Pyro4.naming
```
Deja esta ventana abierta.

**Paso 2: Iniciar el servidor (nueva ventana)**
```powershell
.\.venv\Scripts\python.exe servidor.py
```
Deja esta ventana abierta.

**Paso 3: Ejecutar la simulación (nueva ventana)**
```powershell
.\.venv\Scripts\python.exe simulacion_fallos.py
```

## Escenarios de Fallo Implementados

### 1. Nodo 3 se desconecta durante escritura crítica
- Simula desconexión durante operación de escritura
- Sistema redirige a nodo alternativo
- Verifica integridad de datos

### 2. Nodo con Auditor pierde acceso a disco
- Simula fallo de disco
- Activa modo de escritura en memoria
- Mantiene registros temporales

### 3. Archivo en nodo con latencia extrema
- Simula latencia de 5000ms
- Detecta timeout
- Redirige a nodo alternativo

### 4. Balanceador redirige a nodo saturado
- Simula nodos con diferentes cargas
- Detecta saturación (>80%)
- Cambia algoritmo de balanceo

### 5. Usuario (GestorUsuarios) no responde
- Simula timeouts de red
- Implementa reintentos
- Activa sistema de failover

### 6. ControladorSeguridad reinicia inesperadamente
- Simula reinicio del nodo
- Pérdida de sesiones activas
- Proceso de re-autenticación

## Escenarios de Amenazas de Seguridad

### 7. Interceptación de comunicación Usuario-Archivo
- Simula ataque Man-in-the-Middle
- Sistema detecta tráfico sospechoso
- Activa encriptación punto a punto
- Invalida tokens comprometidos

### 8. Suplantación de interfaz IAuditor
- Objeto malicioso intenta suplantar al Auditor
- Sistema verifica certificados digitales
- Bloquea objeto no autorizado
- Mantiene integridad del sistema

### 9. Acceso no autorizado al objeto Nodo
- Intento de acceso sin autenticación
- Sistema verifica credenciales
- Bloquea IP del atacante
- Registra intento de intrusión

### 10. Canal de comunicación sin cifrado
- Detecta comunicación en texto plano
- Genera par de claves criptográficas
- Establece túnel TLS 1.3
- Cifra toda la comunicación entre nodos

### 11. Acceso desde IP desconocida
- Usuario legítimo desde ubicación no reconocida
- Análisis de riesgo automático
- Autenticación de dos factores (2FA)
- Notificaciones de seguridad al usuario

## Escenarios de Concurrencia y Sincronización

### 12. Escritura concurrente en el mismo archivo
- Dos usuarios modifican el mismo archivo simultáneamente
- Problema de "Lost Update" (actualización perdida)
- Implementa bloqueo optimista
- Control de versiones y detección de conflictos

### 13. Eventos duplicados en el Log
- Múltiples nodos envían el mismo evento
- Sistema recibe entradas duplicadas
- Implementa deduplicación con IDs únicos
- Cache de eventos procesados con ventana temporal

### 14. Sincronización incorrecta entre réplicas
- Archivo replicado en múltiples nodos
- Réplica no sincroniza correctamente
- Cliente lee datos obsoletos
- Implementa Read Repair y protocolo de consenso Quorum

### 15. Inconsistencias en logs distribuidos
- Logs incompletos en diferentes nodos
- Eventos faltantes por partición de red
- Implementa reconciliación con protocolo Gossip
- Merkle Trees para detección eficiente de diferencias

## Salida Esperada

Cada escenario mostrará:
- ✓ Operaciones exitosas (verde)
- ✗ Fallos detectados (rojo)
- → Acciones de recuperación (azul)

## Notas

- Asegúrate de tener los 3 procesos corriendo: nombre server, servidor y simulación
- La simulación tiene delays intencionales para visualizar los procesos
- Cada escenario es independiente y se ejecuta secuencialmente
