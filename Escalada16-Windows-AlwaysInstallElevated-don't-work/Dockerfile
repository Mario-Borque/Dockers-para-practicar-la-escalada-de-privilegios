FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

RUN powershell -Command "Try { Set-Service msiserver -StartupType Demand -ErrorAction Stop } Catch { Write-Host 'msiserver config skipped' }"

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'always_install_elevated_registry'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Cuando un administrador activa "AlwaysInstallElevated" en las políticas 
# de grupo (o directamente en el registro de Windows), le dice al sistema:
# "Permite a los usuarios normales instalar archivos .msi (Microsoft Installer)
# con los máximos privilegios posibles (NT AUTHORITY\SYSTEM)".
# 
# Esto se suele hacer por comodidad para que el administrador no tenga que
# ir puesto por puesto metiendo la contraseña cada vez que un oficinista
# necesita instalar el PDF Reader o el Chrome.
#
# Para explotarlo, el atacante simplemente genera un .msi malicioso y lo ejecuta.
# =========================================================================

# Activar la flag AlwaysInstallElevated en HKEY_LOCAL_MACHINE
RUN reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows\Installer" /v AlwaysInstallElevated /t REG_DWORD /d 1 /f

# Activar la flag AlwaysInstallElevated en HKEY_CURRENT_USER para nuevos perfiles
# (Modificamos NTUSER.DAT en Default para que el usuario 'dom' lo herede al loguearse)
RUN powershell -Command "reg load 'HKU\Test' 'C:\Users\Default\NTUSER.DAT' ; reg add 'HKU\Test\Software\Policies\Microsoft\Windows\Installer' /v AlwaysInstallElevated /t REG_DWORD /d 1 /f ; [System.GC]::Collect() ; Start-Sleep -Milliseconds 500 ; reg unload 'HKU\Test'"

# Exponer puerto SSH
EXPOSE 22

# Tarea para mantener vivo el contenedor
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd; Start-Service msiserver; Write-Host \"[+] Entorno Iniciado...\"; while($true){ Start-Sleep -Seconds 60 }'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]

#Este no funciona por unos problemas con el servicio MSI de los dockers que lo heredan de windows o algo raro.