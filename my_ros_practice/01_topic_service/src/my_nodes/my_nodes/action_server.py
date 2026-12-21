import time, rclpy
from rclpy.node import Node
from rclpy.action import ActionServer

from my_interfaces.action import SumNumbers

class SumActionServer(Node):
    def __init__(self):
        super().__init__("sum_action_server")

        self.action_server = ActionServer(self, SumNumbers, "sum_numbers", self.execute_callback)

    def execute_callback(self, goal_handle):
        target = goal_handle.request.target

        feedback = SumNumbers.Feedback()
        result = SumNumbers.Result()

        total = 0

        for i in range(1, target+1):
            time.sleep(1)

            total += 1

            feedback.progress = i / target * 100.0
            goal_handle.publish_feedback(feedback)

        goal_handle.succeed()

        result.total = total
        return result


def main():
    rclpy.init()
    node = SumActionServer()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()

