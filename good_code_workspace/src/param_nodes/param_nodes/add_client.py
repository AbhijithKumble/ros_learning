import rclpy
from rclpy.node import Node
from custom_interfaces.srv import AddTwoInts

class AdditionClient(Node):
    def __init__(self):
        super().__init__("addition_client")
        
        # Declare parameters
        self.declare_parameter("service_name", "add_two_ints")
        self.declare_parameter("num_a", 5)
        self.declare_parameter("num_b", 3)
        self.declare_parameter("show_iterations", True)
        
        # Get parameters
        service_name = self.get_parameter("service_name").get_parameter_value().string_value
        self.num_a = self.get_parameter("num_a").get_parameter_value().integer_value
        self.num_b = self.get_parameter("num_b").get_parameter_value().integer_value
        self.show_iterations = self.get_parameter("show_iterations").get_parameter_value().bool_value
        
        self.client = self.create_client(AddTwoInts, service_name)
        
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info(f"Service '{service_name}' not available, waiting...")

    def send_request(self):
        request = AddTwoInts.Request()
        request.a = self.num_a
        request.b = self.num_b
        self.future = self.client.call_async(request)

def main(args=None):
    rclpy.init(args=args)
    client = AdditionClient()
    client.send_request()
    
    cnt = 0
    while rclpy.ok():
        cnt += 1
        if client.show_iterations:
            client.get_logger().info(f"Iteration {cnt}: Waiting for response...")
        
        rclpy.spin_once(client, timeout_sec=0.1)
        
        if client.future.done():
            try:
                response = client.future.result()
                client.get_logger().info(f"Result: {client.num_a} + {client.num_b} = {response.sum}")
                client.get_logger().info(f"Total iterations: {cnt}")
            except Exception as e:
                client.get_logger().error(f"Service call failed: {e}")
            break
    
    client.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()