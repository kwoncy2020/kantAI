import rclpy, time
from rclpy.node import Node
from my_interfaces.srv import AddNumbers

class AddClient(Node):
    def __init__(self):
        super().__init__("add_client")

        self.client = self.create_client(AddNumbers, "add_numbers")

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for service...")

    def send_request(self, a, b):
        request = AddNumbers.Request()
        request.a = a
        request.b = b

        return self.client.call_async(request)


def main():
    rclpy.init()
    node = AddClient()
    s_time = time.monotonic()
    print("Sending request")
    future = node.send_request(10,20)
    
    print("Request sent")
    rclpy.spin_until_future_complete(node, future)

    print("Response received")
    print(f"time : {time.monotonic() - s_time}")
    response = future.result()

    node.get_logger().info( f"Result : {response.result}")
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
