#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from custom_interfaces.srv import AddTwoInts

class AdditionService(Node):
    def __init__(self):
        super().__init__("addition_int_service")
        self.srv = self.create_service(
            AddTwoInts,
            "add_two_ints", 
            self.addition_callback
        )

    def addition_callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f"Request: {request.a} + {request.b} = {response.sum}")
        return response

def main(args=None):
    rclpy.init(args=args)
    addition_service = AdditionService()
    rclpy.spin(addition_service)
    addition_service.destroy_node()
    rclpy.shutdown()

if __name__=="__main__":
    main()
