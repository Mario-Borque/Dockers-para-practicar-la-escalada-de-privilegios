FROM mcr.microsoft.com/windows/servercore:ltsc2022

# Establecer CMD como shell principal para evitar problemas de parseo
SHELL ["cmd", "/S", "/C"]

# Instalar OpenSSH Server manual desde GitHub
RUN powershell -Command "[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12; $ErrorActionPreference = 'Stop'; Invoke-WebRequest -Uri 'https://github.com/PowerShell/Win32-OpenSSH/releases/download/v9.5.0.0p1-Beta/OpenSSH-Win64.zip' -OutFile 'C:\OpenSSH.zip' ; Expand-Archive -Path 'C:\OpenSSH.zip' -DestinationPath 'C:\' ; Rename-Item -Path 'C:\OpenSSH-Win64' -NewName 'C:\OpenSSH' ; & 'C:\OpenSSH\install-sshd.ps1' ; Set-Service sshd -StartupType 'Automatic'"

# Crear el usuario
RUN net user dom hola1234. /add

# Crear la flag protegida (solo administradores y sistema pueden leerla)
RUN powershell -Command New-Item -Path C:\ -Name flag.txt -ItemType File -Value 'dll_hijacking'
RUN icacls C:\flag.txt /inheritance:r /grant Administrators:(F) /grant SYSTEM:(F)

# =========================================================================
# Un programa legítimo ejecutado como Administrador busca una librería (.dll)
# para cargar un "Plugin" al arrancar. La librería original no existe o se fue.
# 
# El directorio donde el programa intenta buscar la DLL tiene permisos débiles, 
# lo que permite al atacante crear su propia DLL maliciosa y colocarla ahí. 
# Cuando el programa vuelva a arrancar por parte de un Administrador, 
# ejecutará nuestro código incrustado en la librería inyectada.
# =========================================================================

# Creamos la aplicación vulnerable en C#
RUN powershell -Command New-Item -ItemType Directory -Force -Path 'C:\App'
RUN powershell -Command "$code = 'using System; using System.Reflection; class Program { static void Main() { try { Assembly a = Assembly.LoadFrom(@\"C:\App\Plugin.dll\"); Type t = a.GetType(\"Plugin\"); object inst = Activator.CreateInstance(t); t.GetMethod(\"Run\").Invoke(inst, null); } catch { } } }' ; Set-Content -Path C:\App\main.cs -Value $code ; & C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe -out:C:\App\main.exe C:\App\main.cs ; Remove-Item C:\App\main.cs"

# Asignar permisos débiles a la carpeta (cualquiera puede escribir la DLL aquí)
RUN icacls C:\App /grant Users:(M) /T

# Exponer puerto SSH
EXPOSE 22

# Tarea en background para mantener vivo el contenedor y simular Administrador arrancando la app
RUN powershell -Command "Set-Content -Path C:\entrypoint.ps1 -Value 'Start-Service sshd', 'Write-Host ''[+] Entorno Iniciado...''', 'while($true){', '    Write-Host ''[*] Ejecutando App central...''', '    Start-Process -FilePath ''C:\App\main.exe'' -Wait -WindowStyle Hidden', '    Start-Sleep -Seconds 15', '}'"

# Arrancar el entrypoint
CMD ["powershell", "-File", "C:\\entrypoint.ps1"]
