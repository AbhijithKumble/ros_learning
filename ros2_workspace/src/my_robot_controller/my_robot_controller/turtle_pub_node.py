#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math

class TurtlePubNode(Node):
    def __init__(self):
        super().__init__("turtle_pub_node")
        self.publisher = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        self.timer = self.create_timer(0.05, self.draw_heart)
        self.t = 0.0
        
    def draw_heart(self):
        # Simple flower pattern
        msg = Twist()
        msg.linear.x = 2.0
        msg.angular.z = 5.0 * math.sin(4 * self.t)
        self.publisher.publish(msg)
        self.t += 0.1
        if self.t >= 2 * math.pi:
            self.t = 0.0

def main(args=None):
    rclpy.init(args=args)
    turtle_pub_node = TurtlePubNode()
    rclpy.spin(turtle_pub_node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()