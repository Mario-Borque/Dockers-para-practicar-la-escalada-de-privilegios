FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server
RUN powershell -Command "Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0 ; Set-Service -Name sshd -StartupType 'Automatic'"

# Crear el usuario 
RUN net user dom hola1234. /add

# Crear la flag (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'unquoted_service_path_exploited'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Se crea un servicio cuya ruta "C:\Software\App System\Vulnerable Service\main.exe"
# contiene espacios y NO está envuelta en comillas en el registro.
# 
# Cuando Windows intenta iniciarlo, leerá la ruta buscando ejecutables en cada espacio:
# 1. C:\Software\App.exe
# 2. C:\Software\App System\Vulnerable.exe
# 3. C:\Software\App System\Vulnerable Service\main.exe
# 
# Si un usuario tiene permisos de escritura en C:\Software, puede crear "App.exe"
# y Windows lo ejecutará con permisos de SYSTEM (que es quien arranca el servicio).
# =========================================================================

# Creamos la estructura de directorios vulnerable
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\Software\App System\Personal Service'
RUN powershell -Command "Set-Content -Path 'C:\Software\App System\Personal Service\main.exe' -Value 'dummy_exe'"
# Registramos el servicio sin comillas mediante PowerShell, que lo inyecta como texto puro
RUN powershell -Command New-Service -Name 'UnquotedVuln' -BinaryPathName 'C:\Software\App System\Personal Service\main.exe' -StartupType Manual
# Damos permisos de escritura al atacante (dom) sobre la carpeta raiz C:\Software 
RUN icacls C:\Software /grant dom:(F) /T

# Exponer puerto SSH
EXPOSE 22

# Tarea en background para mantener vivo el contenedor y simular Windows arrancando el servicio
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd', 'Write-Host ''[+] Entorno Iniciado...''', 'while($true){', '    Write-Host ''[*] Intentando arrancar UnquotedVuln...''', '    Start-Service UnquotedVuln -ErrorAction SilentlyContinue', '    Start-Sleep -Seconds 15', '}'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
