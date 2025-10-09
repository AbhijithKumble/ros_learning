#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SubNode(Node):
    def __init__(self):
        super().__init__("sub_node")
        self.node_subscription = self.create_subscription(
            String,
            "/chatter",
            self.print_callback,
            10
        )     

    def print_callback(self, msg:String):
        self.get_logger().info(f'the message: {msg.data}')      

def main(args=None):
    rclpy.init(args=args)

    sub_node = SubNode()
    rclpy.spin(sub_node)

    rclpy.shutdown()

if __name__=="__main__":
    main()
