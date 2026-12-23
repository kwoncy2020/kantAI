import time, rclpy, threading
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.action import GoalResponse, CancelResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor

from my_interfaces.action import SumNumbers

class SumActionServer(Node):
    def __init__(self):
        super().__init__("sum_action_server")

        self.action_group = ReentrantCallbackGroup()
        self.work_lock = threading.Lock()

        # self.action_server = ActionServer(self, SumNumbers, "sum_numbers", self.execute_callback)
        self.action_server = ActionServer(self, SumNumbers, "sum_numbers", 
                                          execute_callback = self.execute_callback,
                                          goal_callback = self.goal_callback,
                                          cancel_callback = self.cancel_callback,
                                          callback_group = self.action_group)

        
    def execute_callback(self, goal_handle):
        target = goal_handle.request.target

        feedback = SumNumbers.Feedback()
        result = SumNumbers.Result()

        total = 0

        try:
            for i in range(1, target+1):
                time.sleep(1)

                if goal_handle.is_cancel_requested:
                    goal_handle.canceled()

                    result.total = total
                    return result

                total += 1

                feedback.progress = i / target * 100.0
                goal_handle.publish_feedback(feedback)

            goal_handle.succeed()

            result.total = total
            return result

        finally:
            self.work_lock.release()


    def goal_callback(self, goal_request):
        if goal_request.target <= 0:
            return GoalResponse.REJECT

        if not self.work_lock.acquire(blocking=False):
            return GoalResponse.REJECT

        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().info("Cancel request received")

        return CancelResponse.ACCEPT

    

def main():
    rclpy.init()
    node = SumActionServer()
    executor = MultiThreadedExecutor(num_threads=2)
    executor.add_node(node)
    try:
        # rclpy.spin(node)
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        node.destroy_node()
        rclpy.try_shutdown()


if __name__ == "__main__":
    main()

