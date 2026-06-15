FROM ubuntu:latest

# Evitar interacción al instalar paquetes
ENV DEBIAN_FRONTEND=noninteractive

# Instalamos lo necesario
RUN apt-get update && apt-get -y upgrade && \
    apt-get install -y \
        openssh-server \
        sudo \
        vim \
        openssl \
        python3

# Crear directorio SSH
RUN mkdir -p /var/run/sshd

# Eliminar usuario por defecto
RUN userdel ubuntu || true
RUN rm -rf /home/ubuntu || true

# Crear usuario 
RUN useradd -rm -d /home/dom -s /bin/bash \
    -p "$(openssl passwd -1 hola)" dom

# Copiar el script python para el reto
COPY script.py /opt/script.py
RUN chmod 755 /opt/script.py


# La etiqueta SETENV permite que las variables de entorno definidas por el
# usuario (como PYTHONPATH) se mantengan cuando se ejecuta el comando como root.
RUN echo "dom ALL=(root) SETENV: NOPASSWD: /usr/bin/python3 /opt/script.py" >> /etc/sudoers

# Copiamos la flag
COPY root.txt /root/root.txt

# Exponer SSH
EXPOSE 22

# Arrancar servicios
CMD service ssh start && tail -f /dev/null
