import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient

from my_interfaces.action import SumNumbers
from action_msgs.msg import GoalStatus


class SumActionClient(Node):
    def __init__(self):
        super().__init__("sum_action_client")

        self.client = ActionClient(self, SumNumbers, "sum_numbers")

        self.finished = False

        self.cancel_sent = False
        self.goal_handle = None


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
        # feedback = feedback_msg.feedback
        progress = feedback_msg.feedback.progress
        self.get_logger().info(f"Progress: {progress:.1f}%")

        if (progress >= 40.0 and not self.cancel_sent and self.goal_handle is not None):
            self.cancel_sent = True 
            cancel_future = self.goal_handle.cancel_goal_async()
            cancel_future.add_done_callback(self.cancel_response_callback)


    def cancel_response_callback(self, cancel_future):
        response = cancel_future.result()

        if response.goals_canseling:
            self.get_logger().info("Cancel accepted")
        else:
            self.get_logger().info("Cancel rejected")



    def result_callback(self, result_future):
        response = result_future.result()

        status = response.status
        total = response.result.total


        if response.status == GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info(f"Success: {total}")
        elif response.status == GoalStatus.STATUS_ABORTED:
            self.get_logger().info(f"Aborted: {total}")
        elif response.status == GoalStatus.STATUS_CANCELED:
            self.get_logger().info(f"Canceled: {total}")

        # self.get_logger().info(f"Status: {response.status}, Result: {response.result.total}")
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

