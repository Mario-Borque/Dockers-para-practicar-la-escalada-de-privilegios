FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub (Bypass a Windows Update y fallos de DNS/Wi-Fi)
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario
RUN net user dom hola1234. /add

# Configurar la contraseña real del usuario 'Administrator' (Admin de la máquina)
# La contraseña secreta será 'Admin!12345'
RUN net user Administrator "Admin!12345"

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'credenciales_almacenadas'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# A lo largo del disco duro de un servidor Windows, los administradores suelen 
# dejar contraseñas olvidadas por prisa, por automatización o por desconocimiento.
# Hemos recreado las 3 fugas de información más famosas de credenciales:
# 1. Archivos de instalación desatendida (Unattend.xml / sysprep.inf).
# 2. Archivos en scripts propios del equipo de sistemas.
# 3. Historial de comandos de PowerShell (ConsoleHost_history.txt).
# =========================================================================

# Fuga 1: Archivo de instalación desatendida (sysprep / Unattend.xml)
# Típico cuando los administradores clonan máquinas virtuales y olvidan borrar el archivo.
RUN powershell -Command New-Item -ItemType Directory -Force -Path C:\Windows\Panther
RUN powershell -Command "Set-Content -Path C:\Windows\Panther\Unattend.xml -Value '<unattend><settings><component><AutoLogon><Username>Administrator</Username><Password><Value>Admin!12345</Value></Password></AutoLogon></component></settings></unattend>'"

# Fuga 2: Scripts de Mantenimiento locales
# Típico archivo que hace copias de seguridad a una unidad de red mapeada.
RUN powershell -Command New-Item -ItemType Directory -Force -Path C:\Scripts
RUN powershell -Command "Set-Content -Path C:\Scripts\db_backup.ps1 -Value '# Script de automatizacion de Base de Datos`r`n$user = \"Administrator\"`r`n$password = \"Admin!12345\"`r`n# TODO: Cifrar esto en produccion'"

# Fuga 3: Historial de comandos de PowerShell
# Ocurre cuando un administrador usa un comando (ej: cambiar clave, lanzar psexec) desde la consola y se queda guardado.
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\Users\dom\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine'
RUN powershell -Command "Set-Content -Path 'C:\Users\dom\AppData\Roaming\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt' -Value 'whoami`r`nipconfig`r`nnet user Administrator Admin!12345`r`ncd C:\`r`nexit'"

# Exponer puerto SSH
EXPOSE 22

# Tarea para mantener vivo el contenedor
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd; Write-Host \"[+] Entorno Iniciado...\"; while($true){ Start-Sleep -Seconds 60 }'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
