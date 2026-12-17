import rclpy
from rclpy.node import Node
from my_interfaces.msg import SensorData

class SensorSubscriber(Node):
    def __init__(self):
        super().__init__("sensor_subscriber")

        self.subscription = self.create_subscription(SensorData, "sensor_data", self.sensor_callback, 10)
        self.count = 0

    def sensor_callback(self, msg):
        f_value = msg.value*1.8 +32
        self.count += 1
        self.get_logger().info(f"{msg.name}: {msg.value} C, {f_value} F, count : {self.count}")


def main():
    rclpy.init()
    node = SensorSubscriber()
    rclpy.spin(node)


if __name__ == "__main__":
    main()