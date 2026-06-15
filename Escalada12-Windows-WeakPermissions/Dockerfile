FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub (Bypass a Windows Update y fallos de DNS/Wi-Fi)
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'weak_ntfs_permissions_exploited'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Un script de mantenimiento (maintenance.bat) se ejecuta periódicamente
# por un usuario administrador (o mediante una tarea programada).
# Sin embargo, la carpeta "C:\IT_Scripts" donde reside tiene permisos 
# débiles, permitiendo al grupo "Users" (cualquier usuario) 
# modificar o sobrescribir los archivos dentro de ella.
# =========================================================================

# Crear estructura y script legítimo
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\IT_Scripts'
RUN powershell -Command "Set-Content -Path 'C:\IT_Scripts\maintenance.bat' -Value 'echo [!] Realizando mantenimiento del servidor...'"
# Aplicar la vulnerabilidad: Damos permiso de Modificación al grupo "Users" a la carpeta y su contenido
RUN icacls C:\IT_Scripts /grant Users:(OI)(CI)(M)

# Exponer puerto SSH
EXPOSE 22

# Tarea en background para simular que un Administrador ejecuta el script periódicamente (Tarea Programada / Cron)
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd', 'Write-Host ''[+] Entorno Iniciado...''', 'while($true){', '    Write-Host ''[*] Ejecutando tarea programada: maintenance.bat...''', '    Start-Process -FilePath ''cmd.exe'' -ArgumentList ''/c C:\IT_Scripts\maintenance.bat'' -Wait -WindowStyle Hidden', '    Start-Sleep -Seconds 15', '}'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
