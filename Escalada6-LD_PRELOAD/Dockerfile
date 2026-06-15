FROM ubuntu:latest

# Evitar interacción al instalar paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Instalamos lo necesario (gcc es requerido para que el atacante compile el exploit)
RUN apt-get update && apt-get -y upgrade && \
    apt-get install -y \
        openssh-server \
        sudo \
        vim \
        openssl \
        gcc \
        make

# Crear directorio SSH 
RUN mkdir -p /var/run/sshd

# Eliminar usuario por defecto
RUN userdel ubuntu || true
RUN rm -rf /home/ubuntu || true

# Crear usuario 'dom'
RUN useradd -rm -d /home/dom -s /bin/bash \
    -p "$(openssl passwd -1 hola)" dom

# Permitimos que la variable de entorno LD_PRELOAD se mantenga (env_keep) 
# durante la ejecución de comandos con sudo usando las mejores prácticas 
# (archivos en sudoers.d).
RUN echo 'Defaults:dom env_keep += "LD_PRELOAD"' > /etc/sudoers.d/dom_ldpreload
RUN echo "dom ALL=(root) NOPASSWD: /usr/bin/find" >> /etc/sudoers.d/dom_ldpreload
RUN chmod 440 /etc/sudoers.d/dom_ldpreload

# Copiamos la flag
COPY root.txt /root/root.txt

# Exponer SSH
EXPOSE 22

# Arrancar servicios
CMD service ssh start && tail -f /dev/null
