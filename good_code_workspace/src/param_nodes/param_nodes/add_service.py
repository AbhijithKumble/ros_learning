import rclpy
from rclpy.node import Node
from custom_interfaces.srv import AddTwoInts

class AdditionService(Node):
    def __init__(self):
        super().__init__("addition_service")
        
        # Declare parameters
        self.declare_parameter("service_name", "add_two_ints")
        self.declare_parameter("delay_seconds", 0.0)
        
        # Get parameters
        service_name = self.get_parameter("service_name").get_parameter_value().string_value
        self.delay = self.get_parameter("delay_seconds").get_parameter_value().double_value
        
        self.srv = self.create_service(AddTwoInts, service_name, self.add_callback)
        self.get_logger().info(f"Addition service started on '{service_name}' with {self.delay}s delay")

    def add_callback(self, request, response):
        if self.delay > 0:
            import time
            time.sleep(self.delay)
        
        response.sum = request.a + request.b
        self.get_logger().info(f"Request: {request.a} + {request.b} = {response.sum}")
        return response

def main(args=None):
    rclpy.init(args=args)
    service = AdditionService()
    rclpy.spin(service)
    service.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()