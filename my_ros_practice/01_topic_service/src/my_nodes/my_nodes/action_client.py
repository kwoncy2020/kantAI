import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from my_interfaces.action import SumNumbers

class SumActionClient(Node):
    def __init__(self):
        super().__init__("sum_action_client")

        self.client = ActionClient(self, SumNumbers, "sum_numbers")

        self.finished = False

    def send_goal(self, target):
        self.client.wait_for_server()

        goal = SumNumbers.Goal()
        goal.target = target

        future = self.client.send_goal_async(goal, feedback_callback=self.feedback_callback)

        future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        self.goal_handle = future.result()

        if not self.goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            self.finished = True
            return

        self.get_logger().info("Goal accepted")

        result_future = self.goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback

        self.get_logger().info(f"Progress: {feedback.progress:.1f}%")

    def result_callback(self, future):
        response = future.result()

        self.get_logger().info(f"Status: {response.status}, Result: {response.result.total}")

        self.finished = True

def main():
    rclpy.init()
    node = SumActionClient()

    try:
        node.send_goal(5)

        while rclpy.ok() and not node.finished:
            rclpy.spin_once(node)

    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()

