import rclpy
from rclpy.node import Node
from circle_interface.srv import CirclePointCheck
import sys

class ClientNode(Node):

    def __init__(self):
        super().__init__("client_node")
        self.client = self.create_client(
            CirclePointCheck,
            '/check_if_point_inside_circle',        
        )

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("service not available, waiting again...")

    def send_request(self):
        request = CirclePointCheck.Request()
        request.center_x = int(sys.argv[1])
        request.center_y = int(sys.argv[2])
        request.radius = int(sys.argv[3])
        request.point_x = int(sys.argv[4])
        request.point_y = int(sys.argv[5])
        self.future = self.client.call_async(request) 

def main(args=None):
    rclpy.init(args=args)
    check_point_in_circle_client = ClientNode()
    check_point_in_circle_client.send_request()
    while rclpy.ok():
        rclpy.spin_once(check_point_in_circle_client, timeout_sec=0.1)
        if check_point_in_circle_client.future.done():
            try:
                response = check_point_in_circle_client.future.result()
            except Exception as e:
                check_point_in_circle_client.get_logger().info(f"Service call failed {e}")
            else:
                check_point_in_circle_client.get_logger().info(f"Result of check_if_point_inside_circle: {response.is_inside}")
            break
    check_point_in_circle_client.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()