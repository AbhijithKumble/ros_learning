import rclpy
from rclpy.node import Node 
from circle_interface.srv import CirclePointCheck

class CheckPointServiceNode(Node):
    def __init__(self):
        super().__init__("check_point_service_node")
        self.srv = self.create_service(
            CirclePointCheck,
            "/check_if_point_inside_circle",
            self.check_point_callback
        )

    def check_point_callback(self, request, response):
        response.is_inside = self.is_point_inside_circle(request.center_x, request.center_y, request.radius, request.point_x, request.point_y)
        self.get_logger().info(f"Circle: ({request.center_x}, {request.center_y}), radius: {request.radius}, Point: ({request.point_x}, {request.point_y}), Inside: {response.is_inside}")
        return response
    
    def is_point_inside_circle(self, x_circle, y_circle, radius, x_point, y_point):
        return (x_point - x_circle) ** 2 + (y_point - y_circle) ** 2 <= radius ** 2

def main():
    rclpy.init()
    check_point_service_node = CheckPointServiceNode()
    rclpy.spin(check_point_service_node)
    check_point_service_node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()