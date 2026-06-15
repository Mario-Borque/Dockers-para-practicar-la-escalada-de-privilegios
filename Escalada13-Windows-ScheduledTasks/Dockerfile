FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub 
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'scheduled_tasks_can_be_hijacked'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# En entornos reales de Windows, muchas acciones repetitivas se gestionan
# apoyándose en el "Task Scheduler" (Programador de Tareas) del sistema.
# 
# Si el script o binario ejecutado por esa tarea programada 
# no tiene sus permisos NTFS asegurados, cualquier atacante que lo Modifique (M)
# ejecutará código como la cuenta bajo la cual corre la tarea (ej: SYSTEM).
# =========================================================================

# Crear estructura, script legítimo y asignar permisos débiles
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\Tasks'
RUN powershell -Command "Set-Content -Path 'C:\Tasks\SystemBackup.bat' -Value 'echo [*] Ejecutando Copia de Seguridad...'"
# Damos permiso a cualquier Usuario Base de modificar o sobrescribir el archivo
RUN icacls C:\Tasks\SystemBackup.bat /grant Users:(M)
# Registrar la tarea programada real de Windows (schtasks)
RUN schtasks.exe /Create /RU "SYSTEM" /TN "Daily_System_Backup" /TR "C:\Tasks\SystemBackup.bat" /SC MINUTE /MO 1 /F

# Exponer puerto SSH
EXPOSE 22

# Tarea en background para mantener vivo el contenedor y la tarea programada activa
# Aseguramos que el servicio "Schedule" nativo de Windows (Task Scheduler) se esté ejecutando en este container
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service Schedule -ErrorAction SilentlyContinue', 'Start-Service sshd', 'Write-Host ''[+] Entorno Iniciado...''', 'while($true){', '    Write-Host ''[*] Contenedor en espera, la Tarea Programada saltara por si sola...''', '    Start-Sleep -Seconds 60', '}'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
