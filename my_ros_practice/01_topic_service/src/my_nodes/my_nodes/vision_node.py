import time, threading, queue, rclpy

from rclpy.node import Node
from rclpy.executors import SingleThreadedExecutor

from my_interfaces.msg import SensorData



class CameraNode(Node):
    def __init__(self):
        super().__init__("camera_node")

        self.frame_id = 0
        self.publisher = self.create_publisher(SensorData, "camera", 1)
        self.timer = self.create_timer(1/30, self.publish_frame)


    def publish_frame(self):
        self.frame_id += 1

        msg = SensorData()
        msg.name = "camera"
        msg.value = float(self.frame_id)

        self.publisher.publish(msg)


class VisionNode(Node):
    def __init__(self):
        super().__init__("vision_node")

        self.frame_queue = queue.Queue(maxsize=1)
        self.result = None
        self.result_lock = threading.Lock()

        self.stop_event = threading.Event()
        self.subscription = self.create_subscription(SensorData, "camera", self.camera_callback, 1)

        self.publisher = self.create_publisher(SensorData, "control_result", 1)
        self.timer = self.create_timer(1/50, self.control_callback)

        self.worker = threading.Thread(target=self.inference_worker)

        self.worker.start()

    def camera_callback(self, msg):
        try: 
            self.frame_queue.put_nowait(msg)
        except queue.Full:
            try:
                self.frame_queue.get_nowait()
            except queue.Empty:
                pass

            self.frame_queue.put_nowait(msg)


    def inference_worker(self):
        while not self.stop_event.is_set():
            try:
                msg = self.frame_queue.get(timeout=0.1)
            except queue.Empty:
                continue

            result = self.inference(msg)

            with self.result_lock:
                self.result = result

    def inference(self, msg):
        time.sleep(0.2)

        return msg.value

    def control_callback(self):
        with self.result_lock:
            result = self.result

        if result is None:
            return

        msg = SensorData()
        msg.name = "control_result"
        msg.value = result
        self.publisher.publish(msg)


def main():
    rclpy.init()

    camera = CameraNode()
    vision = VisionNode()

    executor = SingleThreadedExecutor()

    executor.add_node(camera)
    executor.add_node(vision)

    try:
        executor.spin()

    except KeyboardInterrupt:
        pass

    finally:
        vision.stop_event.set()
        vision.worker.join()

        executor.shutdown()
        camera.destroy_node()
        vision.destroy_node()

        rclpy.try_shutdown()

if __name__ == "__main__":
    main()