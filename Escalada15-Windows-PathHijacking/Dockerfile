FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario de bajos privilegios
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'path_hijacking'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Si un programa ejecutado por un Administrador llama a un ejecutable 
# (por ejemplo "ipconfig") pero no provee la ruta absoluta ("C:\Windows\..."),
# el sistema lo buscará basándose en la variable de entorno %PATH%.
# 
# Si en esa variable hay una carpeta con permisos de escritura para usuarios 
# y dicha carpeta está colocada de las primeras en la lista, un atacante 
# puede crear su propio "ipconfig.exe" en ella y será ejecutado en lugar del real.
# =========================================================================

# Creamos la carpeta insegura y le damos permisos a los usuarios rasos
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\InsecureFolder'
RUN icacls C:\InsecureFolder /grant Users:(M) /T

# Añadimos la carpeta al PRINCIPIO de la variable PATH del Sistema
RUN powershell -Command "$oldPath = [Environment]::GetEnvironmentVariable('PATH', 'Machine'); [Environment]::SetEnvironmentVariable('PATH', 'C:\InsecureFolder;' + $oldPath, 'Machine')"

# Creamos un script de Administrador legítimo (bien protegido) que no usa rutas absolutas
RUN powershell -Command "New-Item -ItemType Directory -Force -Path 'C:\AdminScripts'; Set-Content -Path 'C:\AdminScripts\monitor.bat' -Value ('@echo off' + [char]13 + [char]10 + 'echo [*] Corriendo reporte de red en el servidor...' + [char]13 + [char]10 + 'ipconfig > NUL')"

# Tarea repetitiva para simular Administrador arrancando la app (cada 15 segs)
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd; Write-Host \"[+] Entorno Iniciado...\"; while($true){ Start-Process -FilePath \"cmd.exe\" -ArgumentList \"/c C:\AdminScripts\monitor.bat\" -Wait -WindowStyle Hidden; Write-Host \"[*] Script ejecutado\"; Start-Sleep -Seconds 15 }'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
