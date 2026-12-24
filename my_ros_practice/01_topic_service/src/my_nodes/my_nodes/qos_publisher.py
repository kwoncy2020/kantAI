import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile

from my_interfaces.msg import SensorData

class QoSPublisher(Node):
    def __init__(self):
        super().__init__("qos_publisher")

        self.publisher = self.create_publisher(SensorData, "qos_test", QoSProfile(depth=10))
        
        self.count = 0
        self.timer = self.create_timer(0.1, self.publish_data)

    def publish_data(self):
        self.count += 1

        msg = SensorData()
        msg.name = "sensor"
        msg.value = float(self.count)

        self.publisher.publish(msg)
        self.get_logger().info(f"Published: {self.count}")


def main(args=None):
    rclpy.init(args=args)
    node = QoSPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

