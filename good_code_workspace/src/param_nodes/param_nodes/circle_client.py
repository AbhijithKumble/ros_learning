import rclpy
from rclpy.node import Node
from custom_interfaces.srv import CirclePointCheck

class CircleClient(Node):
    def __init__(self):
        super().__init__("circle_client")
        
        # Declare parameters
        self.declare_parameter("service_name", "check_point_in_circle")
        self.declare_parameter("center_x", 0)
        self.declare_parameter("center_y", 0)
        self.declare_parameter("radius", 5)
        self.declare_parameter("point_x", 3)
        self.declare_parameter("point_y", 4)
        
        # Get parameters
        service_name = self.get_parameter("service_name").get_parameter_value().string_value
        self.center_x = self.get_parameter("center_x").get_parameter_value().integer_value
        self.center_y = self.get_parameter("center_y").get_parameter_value().integer_value
        self.radius = self.get_parameter("radius").get_parameter_value().integer_value
        self.point_x = self.get_parameter("point_x").get_parameter_value().integer_value
        self.point_y = self.get_parameter("point_y").get_parameter_value().integer_value
        
        self.client = self.create_client(CirclePointCheck, service_name)
        
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info(f"Service '{service_name}' not available, waiting...")

    def send_request(self):
        request = CirclePointCheck.Request()
        request.center_x = self.center_x
        request.center_y = self.center_y
        request.radius = self.radius
        request.point_x = self.point_x
        request.point_y = self.point_y
        self.future = self.client.call_async(request)

def main(args=None):
    rclpy.init(args=args)
    client = CircleClient()
    client.send_request()
    
    while rclpy.ok():
        rclpy.spin_once(client, timeout_sec=0.1)
        
        if client.future.done():
            try:
                response = client.future.result()
                client.get_logger().info(
                    f"Point ({client.point_x}, {client.point_y}) is "
                    f"{'inside' if response.is_inside else 'outside'} "
                    f"circle at ({client.center_x}, {client.center_y}) with radius {client.radius}"
                )
            except Exception as e:
                client.get_logger().error(f"Service call failed: {e}")
            break
    
    client.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()