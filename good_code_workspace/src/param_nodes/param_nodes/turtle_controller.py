import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleController(Node):
    def __init__(self):
        super().__init__("turtle_controller")
        
        # Declare parameters
        self.declare_parameter("topic_name", "/turtle1/cmd_vel")
        self.declare_parameter("linear_speed", 2.0)
        self.declare_parameter("angular_speed", 1.0)
        self.declare_parameter("publish_rate", 1.0)
        self.declare_parameter("movement_pattern", "circle")  # circle, square, forward
        
        # Get parameters
        topic_name = self.get_parameter("topic_name").get_parameter_value().string_value
        self.linear_speed = self.get_parameter("linear_speed").get_parameter_value().double_value
        self.angular_speed = self.get_parameter("angular_speed").get_parameter_value().double_value
        rate = self.get_parameter("publish_rate").get_parameter_value().double_value
        self.pattern = self.get_parameter("movement_pattern").get_parameter_value().string_value
        
        self.publisher = self.create_publisher(Twist, topic_name, 10)
        self.timer = self.create_timer(1.0/rate, self.timer_callback)
        self.counter = 0
        
        self.get_logger().info(f"Turtle controller started on '{topic_name}' with '{self.pattern}' pattern")

    def timer_callback(self):
        msg = Twist()
        
        if self.pattern == "circle":
            msg.linear.x = self.linear_speed
            msg.angular.z = self.angular_speed
        elif self.pattern == "square":
            # Simple square pattern
            cycle = self.counter % 8
            if cycle < 2:  # Move forward
                msg.linear.x = self.linear_speed
            elif cycle < 4:  # Turn
                msg.angular.z = self.angular_speed
            # Repeat for 4 sides
        elif self.pattern == "forward":
            msg.linear.x = self.linear_speed
        
        self.publisher.publish(msg)
        self.get_logger().info(f"Published: linear={msg.linear.x:.2f}, angular={msg.angular.z:.2f}")
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    controller = TurtleController()
    rclpy.spin(controller)
    controller.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()