import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import matplotlib.pyplot as plt
import re

class PlotterNode(Node):
    def __init__(self):
        super().__init__('plotter_node')
        # Suscriptor al tópico sensor_data
        self.subscription = self.create_subscription(
            String,
            'sensor_data',
            self.listener_callback,
            10
        )
        # Temporizador para graficar cada 5 segundos
        self.timer = self.create_timer(5.0, self.plot_data)
        
        # Listas para almacenar los datos a graficar
        self.temperaturas = []
        self.tiempos = []
        self.contador = 0

    def listener_callback(self, msg):
        # El mensaje viene en formato: "Temperatura : 25 C"
        # Usamos expresiones regulares para extraer solo el número entero
        match = re.search(r'\d+', msg.data)
        if match:
            temp = int(match.group())
            self.temperaturas.append(temp)
            self.tiempos.append(self.contador)
            self.contador += 1
            self.get_logger().info(f'Dato registrado para gráfica: {temp}°C')

    def plot_data(self):
        if not self.temperaturas:
            return # Si aún no hay datos, no hace nada
        
        plt.figure()
        plt.plot(self.tiempos, self.temperaturas, marker='o', linestyle='-', color='r')
        plt.title('Monitoreo de Temperatura en Red de Sensores')
        plt.xlabel('Lecturas (Tiempo)')
        plt.ylabel('Temperatura (°C)')
        plt.grid(True)
        
        # Guardar la imagen resultante en el volumen compartido
        plt.savefig('/ros2_ws/data/sensor_plot.png')
        plt.close()
        self.get_logger().info('Gráfico actualizado y guardado en /ros2_ws/data/sensor_plot.png')

def main(args=None):
    rclpy.init(args=args)
    node = PlotterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()