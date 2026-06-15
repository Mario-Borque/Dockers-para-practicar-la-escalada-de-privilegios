FROM ubuntu:latest

# Evitar interacción al instalar paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Instalamos lo necesario
RUN apt-get update && apt-get -y upgrade && \
    apt-get install -y \
        openssh-server \
        sudo \
        vim \
        openssl

# Crear directorio SSH
RUN mkdir -p /var/run/sshd

# Eliminar usuario por defecto
RUN userdel ubuntu || true
RUN rm -rf /home/ubuntu || true

# Crear usuario 'dom'
RUN useradd -rm -d /home/dom -s /bin/bash \
    -p "$(openssl passwd -1 hola)" dom

# Cambiar la contraseña a root
RUN echo "root:SuperSecretRoot123" | chpasswd
RUN mkdir -p /etc/myapp
RUN echo "APP_NAME=Web_Portal\nDB_USER=admin\nDB_PASS=SuperSecretRoot123\n" > /etc/myapp/config.conf
RUN chmod 644 /etc/myapp/config.conf

# Copiamos la flag
COPY root.txt /root/root.txt

# Exponer SSH
EXPOSE 22

# Arrancar servicios
CMD service ssh start && tail -f /dev/null
