# Sistema Distribuido de Gestión

## Descripción General

Sistema distribuido empresarial diseñado para gestionar usuarios, archivos y auditoría en múltiples servidores. Implementa acceso concurrente, replicación de datos, autenticación segura y mecanismos de recuperación ante fallos. El sistema utiliza Python Remote Objects (Pyro4) para la comunicación entre objetos distribuidos.

## Tabla de Contenidos

- [Estructura del Proyecto](#estructura-del-proyecto)
- [Arquitectura](#arquitectura)
- [Requisitos del Sistema](#requisitos-del-sistema)
- [Instalación](#instalación)
- [Configuración](#configuración)
- [Ejecución](#ejecución)
- [Componentes del Sistema](#componentes-del-sistema)
- [Características Principales](#características-principales)
- [Simulaciones y Pruebas](#simulaciones-y-pruebas)
- [Documentación Adicional](#documentación-adicional)

## Estructura del Proyecto

```
sistema-gestor/
│
├── src/
│   ├── __init__.py
│   ├── models/                      # Modelos de dominio
│   │   ├── __init__.py
│   │   ├── Usuario.py              # Gestión de usuarios
│   │   ├── Archivo.py              # Gestión de archivos
│   │   └── Nodo.py                 # Representación de nodos
│   │
│   ├── controllers/                 # Controladores de negocio
│   │   ├── __init__.py
│   │   └── ControladorSeguridad.py # Autenticación y seguridad
│   │
│   └── services/                    # Servicios del sistema
│       ├── __init__.py
│       ├── Auditor.py              # Registro de eventos
│       └── BalanceadorCarga.py     # Distribución de carga
│
├── servidor.py                      # Punto de entrada del servidor
├── cliente.py                       # Cliente de prueba
├── simulacion_fallos.py            # Simulador de fallos de red
├── simulacion_amenazas.py          # Simulador de amenazas de seguridad
├── simulacion_concurrencia.py      # Simulador de problemas de concurrencia
├── ejecutar_simulacion.ps1         # Script de ejecución PowerShell
│
├── requirements.txt                 # Dependencias Python
├── README.md                        # Documentación principal
└── INSTRUCCIONES.md                # Guía de escenarios de simulación

```

## Arquitectura

### Diseño del Sistema

El sistema implementa una arquitectura distribuida basada en objetos remotos con los siguientes componentes:

#### 1. Capa de Modelos (src/models/)

**Usuario**
- Gestión de información de usuarios
- Autenticación y autorización
- Operaciones: `autenticar()`, `obtener_info()`, `actualizar_info()`, `desactivar()`

**Archivo**
- Gestión de archivos distribuidos
- Control de versiones y metadata
- Operaciones: `leer()`, `escribir()`, `obtener_metadata()`, `eliminar()`

**Nodo**
- Representación de servidores en la red
- Registro de objetos alojados
- Operaciones: `registrar_objeto()`, `eliminar_objeto()`, `obtener_estado()`, `verificar_salud()`, `replicar_datos()`

#### 2. Capa de Controladores (src/controllers/)

**ControladorSeguridad**
- Autenticación de usuarios mediante tokens
- Encriptación de comunicaciones
- Gestión de sesiones y permisos
- Operaciones: `autenticar_usuario()`, `verificar_token()`, `cerrar_sesion()`, `encriptar_comunicacion()`, `verificar_permisos()`

#### 3. Capa de Servicios (src/services/)

**Auditor**
- Registro centralizado de eventos del sistema
- Consulta y análisis de logs
- Operaciones: `registrar_evento()`, `obtener_registros()`, `limpiar_registros_antiguos()`

**BalanceadorCarga**
- Distribución de carga entre nodos
- Algoritmos: Round Robin y Least Connections
- Operaciones: `registrar_nodo()`, `eliminar_nodo()`, `seleccionar_nodo()`, `actualizar_carga_nodo()`, `cambiar_algoritmo()`

### Comunicación entre Componentes

Todos los componentes utilizan Pyro4 (Python Remote Objects) para la comunicación:
- Registro en servidor de nombres centralizado
- Invocación de métodos remotos transparente
- Serialización automática de datos
- Manejo de errores de red

### Topología de Red

```
                    ┌─────────────────────┐
                    │  Servidor de Nombres│
                    │      Pyro4          │
                    └──────────┬──────────┘
                               │
                ┌──────────────┼──────────────┐
                │              │              │
         ┌──────▼──────┐ ┌────▼─────┐ ┌─────▼──────┐
         │   Nodo 1    │ │  Nodo 2  │ │   Nodo 3   │
         │ localhost   │ │  (futuro)│ │  (futuro)  │
         │  :9090      │ │          │ │            │
         └─────────────┘ └──────────┘ └────────────┘
              │
    ┌─────────┼─────────┐
    │         │         │
┌───▼───┐ ┌──▼──┐ ┌────▼────┐
│Usuario│ │Arch.│ │Auditor  │
└───────┘ └─────┘ └─────────┘
```

## Requisitos del Sistema

### Software Requerido

- Python 3.8 o superior
- pip (gestor de paquetes Python)
- PowerShell 5.1 o superior (Windows)

### Dependencias Python

- Pyro4 == 4.82

## Instalación

### 1. Clonar o Descargar el Proyecto

```bash
cd "C:\Users\Efrain PC\Desktop\sistema gestor"
```

### 2. Crear Entorno Virtual (Recomendado)

```powershell
python -m venv .venv
```

### 3. Activar Entorno Virtual

**Windows PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows CMD:**
```cmd
.venv\Scripts\activate.bat
```

### 4. Instalar Dependencias

```powershell
pip install -r requirements.txt
```

## Configuración

### Configuración del Servidor

El servidor está configurado por defecto para ejecutarse en:
- **Host:** localhost
- **Puerto:** 9090

Para cambiar la configuración, editar `servidor.py`:

```python
daemon = Pyro4.Daemon(host="localhost", port=9090)
```

### Configuración del Servidor de Nombres

El servidor de nombres Pyro4 utiliza la configuración por defecto:
- **Host:** localhost
- **Puerto:** 9090

## Ejecución

### Método 1: Ejecución Automatizada (Recomendado)

Utilice el script PowerShell para una ejecución simplificada:

```powershell
.\ejecutar_simulacion.ps1
```

**Opciones disponibles:**
1. Iniciar servidor
2. Ejecutar simulación de fallos de red y nodos
3. Ejecutar simulación de amenazas de seguridad
4. Ejecutar simulación de concurrencia y sincronización
5. Ejecutar cliente de prueba básico
6. Iniciar servidor de nombres Pyro4
7. Ejecutar todas las simulaciones secuencialmente

### Método 2: Ejecución Manual

#### Paso 1: Iniciar Servidor de Nombres Pyro4

```powershell
.\.venv\Scripts\python.exe -m Pyro4.naming
```

Mantener esta terminal abierta.

#### Paso 2: Iniciar Servidor Principal (Nueva Terminal)

```powershell
cd "C:\Users\Efrain PC\Desktop\sistema gestor"
.\.venv\Scripts\python.exe servidor.py
```

Mantener esta terminal abierta.

#### Paso 3: Ejecutar Cliente o Simulaciones (Nueva Terminal)

**Cliente de prueba básico:**
```powershell
.\.venv\Scripts\python.exe cliente.py
```

**Simulación de fallos:**
```powershell
.\.venv\Scripts\python.exe simulacion_fallos.py
```

**Simulación de amenazas:**
```powershell
.\.venv\Scripts\python.exe simulacion_amenazas.py
```

**Simulación de concurrencia:**
```powershell
.\.venv\Scripts\python.exe simulacion_concurrencia.py
```

## Componentes del Sistema

### Usuario
Gestiona la información y autenticación de usuarios en el sistema distribuido.

**Atributos:**
- `id_usuario`: Identificador único del usuario
- `nombre`: Nombre completo del usuario
- `email`: Correo electrónico (usado para autenticación)
- `password_hash`: Hash de la contraseña
- `activo`: Estado de la cuenta

**Métodos principales:**
- `autenticar(password)`: Verifica credenciales del usuario
- `obtener_info()`: Retorna información del usuario
- `actualizar_info(nombre, email)`: Actualiza datos del usuario
- `desactivar()`: Desactiva la cuenta de usuario

### Archivo
Gestiona archivos distribuidos con soporte para metadata y control de versiones.

**Atributos:**
- `id_archivo`: Identificador único del archivo
- `nombre`: Nombre del archivo
- `ruta`: Ruta en el sistema
- `tamaño`: Tamaño en bytes
- `propietario_id`: ID del usuario propietario
- `contenido`: Contenido binario del archivo

**Métodos principales:**
- `leer()`: Lee el contenido del archivo
- `escribir(contenido)`: Escribe contenido en el archivo
- `obtener_metadata()`: Retorna metadata del archivo
- `eliminar()`: Elimina el archivo

### Auditor
Servicio centralizado de registro de eventos para auditoría y análisis.

**Atributos:**
- `id_auditor`: Identificador del servicio de auditoría
- `registros`: Lista de eventos registrados

**Métodos principales:**
- `registrar_evento(tipo, usuario_id, objeto_id, descripcion)`: Registra un evento
- `obtener_registros(usuario_id, fecha_inicio, fecha_fin)`: Consulta logs con filtros
- `limpiar_registros_antiguos(dias)`: Limpia logs antiguos

### Nodo
Representa un servidor físico o virtual en la red distribuida.

**Atributos:**
- `id_nodo`: Identificador único del nodo
- `direccion`: Dirección IP o hostname
- `puerto`: Puerto de comunicación
- `activo`: Estado operacional
- `objetos_alojados`: Diccionario de objetos en este nodo
- `carga`: Nivel de carga actual

**Métodos principales:**
- `registrar_objeto(tipo, id, uri)`: Registra un objeto en el nodo
- `eliminar_objeto(id)`: Elimina un objeto del nodo
- `obtener_estado()`: Retorna estado actual del nodo
- `verificar_salud()`: Verifica disponibilidad del nodo
- `replicar_datos(datos)`: Recibe datos replicados

### ControladorSeguridad
Gestiona la autenticación, autorización y encriptación del sistema.

**Atributos:**
- `id_controlador`: Identificador del controlador
- `usuarios_autenticados`: Diccionario de usuarios autenticados
- `tokens_activos`: Diccionario de tokens de sesión

**Métodos principales:**
- `autenticar_usuario(email, password)`: Autentica y genera token
- `verificar_token(token)`: Valida token de sesión
- `cerrar_sesion(token)`: Invalida token de sesión
- `encriptar_comunicacion(mensaje, clave)`: Encripta mensajes
- `verificar_permisos(token, recurso_id, accion)`: Verifica permisos

### BalanceadorCarga
Distribuye la carga de trabajo entre los nodos disponibles.

**Atributos:**
- `id_balanceador`: Identificador del balanceador
- `nodos`: Diccionario de nodos registrados
- `algoritmo`: Algoritmo de balanceo activo

**Métodos principales:**
- `registrar_nodo(id, uri)`: Registra un nodo en el balanceador
- `eliminar_nodo(id)`: Elimina un nodo del balanceador
- `seleccionar_nodo()`: Selecciona nodo óptimo según algoritmo
- `actualizar_carga_nodo(id, carga)`: Actualiza métrica de carga
- `cambiar_algoritmo(algoritmo)`: Cambia algoritmo de balanceo

## Características Principales

### 1. Seguridad

**Autenticación**
- Sistema basado en tokens de sesión
- Generación de tokens seguros con `secrets`
- Almacenamiento hash de contraseñas

**Encriptación**
- Encriptación de comunicaciones entre objetos
- Hash SHA-256 para mensajes críticos
- Soporte para túneles TLS

**Auditoría**
- Registro de todos los eventos del sistema
- Trazabilidad completa de operaciones
- Consulta de logs con filtros avanzados

### 2. Escalabilidad

**Balanceo de Carga**
- Algoritmo Round Robin para distribución uniforme
- Algoritmo Least Connections para optimización
- Registro dinámico de nuevos nodos

**Replicación**
- Soporte para réplicas de datos
- Sincronización entre nodos
- Consistencia eventual

### 3. Tolerancia a Fallos

**Detección de Fallos**
- Verificación de salud de nodos (health checks)
- Detección de timeouts y desconexiones
- Monitoreo de disponibilidad

**Recuperación**
- Failover automático a nodos alternativos
- Reintento de operaciones fallidas
- Restauración de estado desde réplicas

**Manejo de Concurrencia**
- Control de escrituras concurrentes
- Deduplicación de eventos
- Sincronización de réplicas

## Simulaciones y Pruebas

El sistema incluye tres módulos de simulación para demostrar capacidades avanzadas:

### 1. Simulación de Fallos de Red y Nodos (simulacion_fallos.py)

Demuestra la tolerancia a fallos del sistema mediante 6 escenarios:

1. **Desconexión de nodo durante escritura crítica**
   - Simula fallo durante operación de I/O
   - Redirige operación a nodo alternativo
   - Verifica integridad de datos

2. **Pérdida de acceso a disco en nodo con Auditor**
   - Simula fallo de almacenamiento
   - Activa modo de escritura en memoria
   - Mantiene registros temporales

3. **Latencia extrema en acceso a archivos**
   - Simula latencia de red de 5000ms
   - Detecta y maneja timeouts
   - Redirige a nodo con mejor latencia

4. **Saturación de nodo por balanceador**
   - Simula nodo con carga al 95%
   - Detecta saturación automáticamente
   - Cambia algoritmo de balanceo dinámicamente

5. **Objeto Usuario no responde**
   - Simula timeout de red
   - Implementa reintentos con backoff
   - Activa sistema de failover

6. **Reinicio inesperado de ControladorSeguridad**
   - Simula reinicio de servicio
   - Gestiona pérdida de sesiones activas
   - Implementa re-autenticación automática

### 2. Simulación de Amenazas de Seguridad (simulacion_amenazas.py)

Demuestra las medidas de seguridad mediante 5 escenarios:

7. **Interceptación de comunicación (Man-in-the-Middle)**
   - Detecta tráfico sospechoso
   - Invalida tokens comprometidos
   - Activa encriptación punto a punto

8. **Suplantación de interfaz de Auditor**
   - Valida certificados digitales
   - Bloquea objetos no autorizados
   - Mantiene integridad del sistema

9. **Acceso no autorizado a Nodo**
   - Verifica credenciales de acceso
   - Bloquea IPs maliciosas
   - Registra intentos de intrusión

10. **Canal de comunicación sin cifrado**
    - Detecta comunicación en texto plano
    - Genera claves criptográficas
    - Establece túnel TLS 1.3

11. **Acceso desde IP desconocida**
    - Analiza riesgo automáticamente
    - Implementa autenticación 2FA
    - Envía notificaciones de seguridad

### 3. Simulación de Concurrencia y Sincronización (simulacion_concurrencia.py)

Demuestra el manejo de concurrencia mediante 4 escenarios:

12. **Escritura concurrente en archivo**
    - Detecta problema de "Lost Update"
    - Implementa bloqueo optimista
    - Resuelve conflictos con versionado

13. **Eventos duplicados en logs**
    - Detecta duplicación desde múltiples nodos
    - Implementa deduplicación con IDs únicos
    - Mantiene cache temporal de eventos

14. **Desincronización de réplicas**
    - Detecta inconsistencias entre réplicas
    - Implementa Read Repair
    - Aplica protocolo de consenso Quorum

15. **Inconsistencias en logs distribuidos**
    - Detecta eventos faltantes
    - Implementa reconciliación con Gossip
    - Utiliza Merkle Trees para eficiencia

### Ejecución de Simulaciones

**Simulación individual:**
```powershell
.\.venv\Scripts\python.exe simulacion_fallos.py
.\.venv\Scripts\python.exe simulacion_amenazas.py
.\.venv\Scripts\python.exe simulacion_concurrencia.py
```

**Todas las simulaciones:**
```powershell
.\ejecutar_simulacion.ps1
# Seleccionar opción 7
```

## Documentación Adicional

### Archivos de Documentación

- **INSTRUCCIONES.md**: Guía detallada de todos los escenarios de simulación
- **requirements.txt**: Lista completa de dependencias del proyecto

### Recursos Adicionales

**Pyro4 Documentation:**
https://pyro4.readthedocs.io/

**Conceptos de Sistemas Distribuidos:**
- Consistencia eventual
- CAP Theorem
- Algoritmos de consenso
- Replicación de datos
- Balanceo de carga

## Solución de Problemas

### Error: "Cannot locate NS"

**Causa:** El servidor de nombres Pyro4 no está ejecutándose.

**Solución:**
```powershell
.\.venv\Scripts\python.exe -m Pyro4.naming
```

### Error: "Connection refused"

**Causa:** El servidor principal no está ejecutándose o el puerto está en uso.

**Solución:**
1. Verificar que el servidor esté corriendo
2. Verificar que el puerto 9090 esté disponible
3. Revisar configuración de firewall

### Error: "Import could not be resolved"

**Causa:** Dependencias no instaladas o entorno virtual no activado.

**Solución:**
```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Licencia

Este proyecto es material académico para demostración de conceptos de sistemas distribuidos.

## Autor

Sistema desarrollado como proyecto académico para la materia de Sistemas Distribuidos.

## Fecha de Creación

Octubre 2025
