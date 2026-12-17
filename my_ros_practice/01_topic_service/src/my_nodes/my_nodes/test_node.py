import rclpy, time
from rclpy.node import Node

from my_interfaces.msg import SensorData
from my_interfaces.srv import AddNumbers

class TestNode(Node):
    def __init__(self):
        super().__init__("test_node")

        self.publisher = self.create_publisher(
            SensorData, "sensor_data", 10
        )

        self.service = self.create_service(AddNumbers, "add_numbers", self.add_callback)

        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = SensorData()
        msg.name = "temperature"
        msg.value = 25.5

        self.publisher.publish(msg)

    def add_callback(self, request, response):
        self.get_logger().info("Service START")
        time.sleep(5)
        response.result = request.a + request.b
        self.get_logger().info("Service END")
        
        return response


def main():
    rclpy.init()
    node = TestNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()

if __name__ == "__main__":
    main()