FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer PowerShell como shell principal para el setup
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server
RUN powershell -Command Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0 ; powershell -Command Set-Service -Name sshd -StartupType 'Automatic'

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'Permisos inseguros en archivo de servicio'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# Crear el entorno del servicio vulnerable
RUN powershell -Command New-Item -ItemType Directory -Force -Path C:\PersonalService
RUN powershell -Command "Set-Content -Path C:\PersonalService\run.bat -Value 'echo Servicio ejecutandose... >> C:\PersonalService\log.txt'"

# Permisos para que el usuario 'dom' pueda modificar el directorio y archivos
RUN icacls C:\PersonalService /grant dom:(M)
RUN icacls C:\PersonalService\run.bat /grant dom:(M)

# Exponer puerto SSH
EXPOSE 22

# Crear el entrypoint que ejecuta run.bat cada 15 segundos (sin usar sc.exe)
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd', 'Write-Host ''[+] Entorno Iniciado...''', 'while($true) {', '    & ''C:\PersonalService\run.bat''', '    Start-Sleep -Seconds 15', '}'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
