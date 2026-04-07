# Usar la imagen oficial de ROS 2 Jazzy Desktop
FROM osrf/ros:jazzy-desktop

# Actualizar el sistema e instalar las extensiones de colcon y matplotlib para graficar
RUN apt-get update && apt-get upgrade -y && apt-get install -y \
    python3-colcon-common-extensions \
    python3-matplotlib \
    nano \
    && rm -rf /var/lib/apt/lists/*

# Crear la estructura de directorios para el workspace y los datos
RUN mkdir -p /ros2_ws/src \
    && mkdir -p /ros2_ws/data

# Establecer el directorio de trabajo por defecto
WORKDIR /ros2_ws

# Mantener el entrypoint oficial de la imagen (que ejecuta ros_entrypoint.sh)
# Esto asegura que el entorno de ROS 2 se cargue automáticamente al iniciar.
ENTRYPOINT ["/ros_entrypoint.sh"]
CMD ["bash"]