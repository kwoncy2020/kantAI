import rclpy, time, threading
from rclpy.node import Node
from my_interfaces.msg import SensorData
from my_interfaces.srv import AddNumbers

from rclpy.executors import SingleThreadedExecutor
from my_nodes.test_node import TestNode

class CombinedNode(Node):
    def __init__(self):
        super().__init__("combined_node")
        self.count = 0
        self.timer1 = self.create_timer(0.5, self.timer1_callback)
        self.timer2 = self.create_timer(2.0, self.timer2_callback)
        self.timer3 = self.create_timer(0.1, self.timer3_callback)


        self.subscriber = self.create_subscription(SensorData, "sensor_data", self.sensor_callback, 10)

        self.s_client = self.create_client(AddNumbers, "add_numbers")

        while not self.s_client.wait_for_service(timeout_sec=5.0):
            self.get_logger().info("waiting for service...")

    def sensor_callback(self, msg):
        f_value = msg.value*1.8 +32
        self.count += 1
        self.get_logger().info(f"subs Thread: {threading.get_ident()} \n{msg.name}: {msg.value} C, {f_value} F, count : {self.count}")

    def send_request(self, a, b):
        req = AddNumbers.Request(a=a,b=b)
        return self.s_client.call_async(req)

    def timer1_callback(self):
        self.get_logger().info(f"Timer 1 - Thread: {threading.get_ident()}")
    def timer2_callback(self):
        self.get_logger().info(f"Timer 2 - Thread: {threading.get_ident()}")
    def timer3_callback(self):
        self.get_logger().info(f"Timer 3 - Thread: {threading.get_ident()}")



def main():
    rclpy.init()
    # node = CombinedNode()
    
    # future = node.send_request(10,20)
    # rclpy.spin_until_future_complete(node, future)
    # print(future.result())
    # rclpy.spin(node)


    # for i in range(10):
    #     print(f'--- spin_once {i + 1} START ---')

    #     rclpy.spin_once(node, timeout_sec=2.0)

    #     print(f'--- spin_once {i + 1} END ---')

    node1 = TestNode()
    node2 = CombinedNode()

    executor = SingleThreadedExecutor()

    executor.add_node(node1)
    executor.add_node(node2)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        node1.destroy_node()
        node2.destroy_node()
        rclpy.try_shutdown()



    # node.destroy_node()
    # rclpy.shutdown()


if __name__ == "__main__":
    main()

