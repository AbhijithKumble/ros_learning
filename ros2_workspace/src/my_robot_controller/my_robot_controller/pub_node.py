#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class PubNode(Node):
    def __init__(self):
        super().__init__("pub_node", allow_undeclared_parameters=True, automatically_declare_parameters_from_overrides=True)
        self.publisher = self.create_publisher(
            String, 
            "/chatter",
            10
        ) 
        self.timer_ = self.create_timer(0.5, self.print_callback)

    def print_callback(self):
        msg = String()
        msg.data = "Hello from ROS2"
        self.publisher.publish(msg)
        self.get_logger().info("Hello from ROS2")
        

def main(args=None):
    rclpy.init(args=args)
    pub_node = PubNode()
    rclpy.spin(pub_node)
    rclpy.shutdown()

if __name__=="__main__":
    main()
