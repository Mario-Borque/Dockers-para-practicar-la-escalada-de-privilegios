FROM ubuntu:latest

# Evitar interacción al instalar paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Instalamos Docker y dependencias necesarias para correr dockerd internamente (Docker-in-Docker)
RUN apt-get update && apt-get -y upgrade && \
    apt-get install -y \
        openssh-server \
        sudo \
        vim \
        openssl \
        docker.io \
        iptables

# Crear directorio SSH 
RUN mkdir -p /var/run/sshd

# Eliminar usuario por defecto
RUN userdel ubuntu || true
RUN rm -rf /home/ubuntu || true

# Crear usuario 'dom'
RUN useradd -rm -d /home/dom -s /bin/bash \
    -p "$(openssl passwd -1 hola)" dom


# Pertenecer al grupo "docker" equivale a ser root, ya que el usuario puede
# instanciar contenedores que monten el directorio raíz "/" del sistema
# y modificar archivos sensibles sin restricciones.
RUN usermod -aG docker dom

# Copiamos la flag
COPY root.txt /root/root.txt
RUN chmod 600 /root/root.txt

# Crear un entrypoint para arrancar dockerd y ssh automáticamente
# Usamos el driver vfs para evitar problemas de anidamiento de OverlayFS
RUN echo '#!/bin/bash\n\
dockerd --storage-driver=vfs > /var/log/dockerd.log 2>&1 &\n\
service ssh start\n\
exec "$@"' > /entrypoint.sh && chmod +x /entrypoint.sh

# Exponer SSH
EXPOSE 22

# Definir el entrypoint
ENTRYPOINT ["/entrypoint.sh"]

# Mantener activo por defecto si no se le pasa /bin/bash
CMD ["tail", "-f", "/dev/null"]

#Si se quiere correr este necesita sudo docker run --privileged -d -p 2222:22 --name vulnerable-docker vulnerable-docker