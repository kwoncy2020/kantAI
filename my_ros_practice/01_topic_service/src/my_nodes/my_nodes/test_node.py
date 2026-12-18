import rclpy, time, threading, os
from rclpy.node import Node

from my_interfaces.msg import SensorData
from my_interfaces.srv import AddNumbers

from rclpy.callback_groups import MutuallyExclusiveCallbackGroup
from rclpy.callback_groups import ReentrantCallbackGroup

from threading import Lock

class TestNode(Node):
    def __init__(self):
        super().__init__("test_node")

        # self.service_group = MutuallyExclusiveCallbackGroup()
        self.service_group = ReentrantCallbackGroup()
        self.request_count = 0

        self.request_count_lock = Lock()

        self.accum_value = 0
        self.request_accum_value_lock = Lock()

        self.publisher = self.create_publisher(
            SensorData, "sensor_data", 10
        )
        
        self.service = self.create_service(AddNumbers, "add_numbers", self.add_callback, callback_group=self.service_group)

        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        msg = SensorData()
        msg.name = "temperature"
        msg.value = 25.5

        self.publisher.publish(msg)
        # self.get_logger().info(f"Publisher - PID: {os.getpid()}, \nTID: {threading.get_ident()}")

    def add_callback(self, request, response):
        with self.request_count_lock:
            request_id = self.request_count
            self.request_count = request_id + 1

        self.get_logger().info(f"Service START")
        # self.get_logger().info(f"Service START: {request.a} + {request.b}")
        time.sleep(5)

        response.result = request.a + request.b
        with self.request_accum_value_lock:
            self.accum_value += response.result
        self.get_logger().info(f"Request ID: {request_id}, Result: {response.result}, accum_value: {self.accum_value}")
        self.get_logger().info(f"Service END")
        # self.get_logger().info(f"Service END: {request.a} + {request.b} = {response.result}")
        self.get_logger().info(f"request_count: {self.request_count}")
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