# Script PowerShell para ejecutar la simulación de fallos

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   SISTEMA DISTRIBUIDO - SIMULACIÓN" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar que el servidor esté corriendo
Write-Host "Verificando estado del sistema..." -ForegroundColor Yellow

$pythonPath = ".\.venv\Scripts\python.exe"

# Verificar si existe el entorno virtual
if (-not (Test-Path $pythonPath)) {
    Write-Host "ERROR: Entorno virtual no encontrado" -ForegroundColor Red
    Write-Host "Ejecuta primero: python -m venv .venv" -ForegroundColor Yellow
    exit 1
}

Write-Host ""
Write-Host "Opciones disponibles:" -ForegroundColor Green
Write-Host "1. Iniciar servidor" -ForegroundColor White
Write-Host "2. Ejecutar simulación de fallos" -ForegroundColor White
Write-Host "3. Ejecutar simulación de amenazas de seguridad" -ForegroundColor White
Write-Host "4. Ejecutar simulación de concurrencia y sincronización" -ForegroundColor White
Write-Host "5. Ejecutar cliente de prueba" -ForegroundColor White
Write-Host "6. Iniciar servidor de nombres Pyro4" -ForegroundColor White
Write-Host "7. Ejecutar TODAS las simulaciones" -ForegroundColor White
Write-Host ""

$opcion = Read-Host "Selecciona una opción (1-7)"

switch ($opcion) {
    "1" {
        Write-Host "`nIniciando servidor..." -ForegroundColor Yellow
        & $pythonPath servidor.py
    }
    "2" {
        Write-Host "`nEjecutando simulación de fallos..." -ForegroundColor Yellow
        & $pythonPath simulacion_fallos.py
    }
    "3" {
        Write-Host "`nEjecutando simulación de amenazas de seguridad..." -ForegroundColor Yellow
        & $pythonPath simulacion_amenazas.py
    }
    "4" {
        Write-Host "`nEjecutando simulación de concurrencia y sincronización..." -ForegroundColor Yellow
        & $pythonPath simulacion_concurrencia.py
    }
    "5" {
        Write-Host "`nEjecutando cliente de prueba..." -ForegroundColor Yellow
        & $pythonPath cliente.py
    }
    "6" {
        Write-Host "`nIniciando servidor de nombres Pyro4..." -ForegroundColor Yellow
        & $pythonPath -m Pyro4.naming
    }
    "7" {
        Write-Host "`nIniciando servidor de nombres Pyro4..." -ForegroundColor Yellow
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "& '$pythonPath' -m Pyro4.naming"
        
        Start-Sleep -Seconds 2
        
        Write-Host "Iniciando servidor..." -ForegroundColor Yellow
        Start-Process powershell -ArgumentList "-NoExit", "-Command", "& '$pythonPath' servidor.py"
        
        Start-Sleep -Seconds 3
        
        Write-Host "Ejecutando simulación de fallos..." -ForegroundColor Yellow
        & $pythonPath simulacion_fallos.py
        
        Write-Host "`n`nPresiona Enter para continuar con amenazas de seguridad..." -ForegroundColor Cyan
        Read-Host
        
        Write-Host "Ejecutando simulación de amenazas de seguridad..." -ForegroundColor Yellow
        & $pythonPath simulacion_amenazas.py
        
        Write-Host "`n`nPresiona Enter para continuar con concurrencia..." -ForegroundColor Cyan
        Read-Host
        
        Write-Host "Ejecutando simulación de concurrencia y sincronización..." -ForegroundColor Yellow
        & $pythonPath simulacion_concurrencia.py
    }
    default {
        Write-Host "`nOpción inválida" -ForegroundColor Red
    }
}

Write-Host "`nPresiona cualquier tecla para salir..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
