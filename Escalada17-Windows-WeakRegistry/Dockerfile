FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'permisos_debiles_en_registro'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Los servicios de Windows se configuran guardando parámetros en el registro:
# HKLM\SYSTEM\CurrentControlSet\Services\<NombreDelServicio>
# En el valor "ImagePath" (Ruta a la imagen), el sistema sabe qué archivo
# ejecutar cuando arranca el servicio (y lo hace como "SYSTEM").
#
# A veces, por error (o después de instalar software de terceros), los permisos
# de esa clave del registro quedan abiertos a cualquier usuario de la oficina.
# Un atacante puede cambiar la ruta ejecutable (ImagePath) por su virus,
# esperar a que el servicio se reinicie, y su código se ejecutará con poder total.
# =========================================================================

# Creamos el servicio que el sistema ejecutará
RUN powershell -Command New-Item -ItemType Directory -Force -Path C:\RegService
RUN powershell -Command "Set-Content -Path C:\RegService\legit.bat -Value 'echo [!] Servicio Legitimo Corriendo...'"
RUN sc.exe create VulnerableRegSvc binPath= "cmd.exe /c C:\RegService\legit.bat" start= demand obj= LocalSystem

# Modificamos los permisos de la CLAVE DEL REGISTRO correspondiente a este servicio
# usando la herramienta nativa de PowerShell (Get-Acl / Set-Acl) para dar Full Control
# a los 'Usuarios' normales.
RUN powershell -Command "$rule = New-Object System.Security.AccessControl.RegistryAccessRule('Users', 'FullControl', 'Allow'); $path = 'HKLM:\SYSTEM\CurrentControlSet\Services\VulnerableRegSvc'; $acl = Get-Acl $path; $acl.AddAccessRule($rule); Set-Acl -Path $path -AclObject $acl"

# Exponer puerto SSH
EXPOSE 22

# Tarea en background para simular Administrador arrancando el servicio fallido 
# para que el sistema lea la nueva ruta inyectada.
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd; Write-Host \"[+] Entorno Iniciado...\"; while($true){ sc.exe start VulnerableRegSvc | Out-Null; Start-Sleep -Seconds 15 }'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
