import rclpy
from rclpy.node import Node
from custom_interfaces.srv import CirclePointCheck

class CircleService(Node):
    def __init__(self):
        super().__init__("circle_service")
        
        # Declare parameters
        self.declare_parameter("service_name", "check_point_in_circle")
        
        # Get parameters
        service_name = self.get_parameter("service_name").get_parameter_value().string_value
        
        self.srv = self.create_service(CirclePointCheck, service_name, self.check_callback)
        self.get_logger().info(f"Circle service started on '{service_name}'")

    def check_callback(self, request, response):
        distance_sq = (request.point_x - request.center_x) ** 2 + (request.point_y - request.center_y) ** 2
        response.is_inside = distance_sq <= request.radius ** 2
        
        self.get_logger().info(
            f"Circle: ({request.center_x}, {request.center_y}), radius: {request.radius}, "
            f"Point: ({request.point_x}, {request.point_y}), Inside: {response.is_inside}"
        )
        return response

def main(args=None):
    rclpy.init(args=args)
    service = CircleService()
    rclpy.spin(service)
    service.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()