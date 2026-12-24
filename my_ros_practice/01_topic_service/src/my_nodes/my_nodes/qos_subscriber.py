import time, rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile

from my_interfaces.msg import SensorData

class QoSSubscriber(Node):
    def __init__(self):
        super().__init__("qos_subscriber")

        # self.subscription = self.create_subscription(SensorData, "qos_test", self.sensor_callback, QoSProfile(depth=10))
        self.subscription = self.create_subscription(SensorData, "qos_test", self.sensor_callback, QoSProfile(depth=1))

    def sensor_callback(self, msg):
        self.get_logger().info(f"Received: {int(msg.value)}")

        time.sleep(0.35)

def main(args=None):
    rclpy.init(args=args)
    node = QoSSubscriber()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()

