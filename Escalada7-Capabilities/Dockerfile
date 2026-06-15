FROM ubuntu:latest

# Evitar interacción al instalar paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Instalamos lo necesario (libcap2-bin es necesario para ejecutar setcap/getcap)
RUN apt-get update && apt-get -y upgrade && \
    apt-get install -y \
        openssh-server \
        sudo \
        vim \
        openssl \
        python3 \
        libcap2-bin

# Crear directorio SSH 
RUN mkdir -p /var/run/sshd

# Eliminar usuario por defecto
RUN userdel ubuntu || true
RUN rm -rf /home/ubuntu || true

# Crear usuario 'dom'
RUN useradd -rm -d /home/dom -s /bin/bash \
    -p "$(openssl passwd -1 hola)" dom

# setcap cap_setuid+ep permite a un binario cambiar el UID (User ID)
# sin necesidad de ser un binario SUID en el sistema de permisos.
# Aclaración: setcap no funciona sobre enlaces simbólicos, se aplica al archivo.
RUN setcap cap_setuid+ep $(readlink -f /usr/bin/python3)

# Copiamos la flag
COPY root.txt /root/root.txt

# Exponer SSH
EXPOSE 22

# Arrancar servicios
CMD service ssh start && tail -f /dev/null
