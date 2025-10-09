import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Publisher(Node):
    def __init__(self):
        super().__init__("publisher")
        
        # Declare parameters
        self.declare_parameter("topic_name", "chatter")
        self.declare_parameter("message_prefix", "Hello")
        self.declare_parameter("publish_rate", 1.0)
        
        # Get parameters
        topic_name = self.get_parameter("topic_name").get_parameter_value().string_value
        self.message_prefix = self.get_parameter("message_prefix").get_parameter_value().string_value
        rate = self.get_parameter("publish_rate").get_parameter_value().double_value
        
        self.publisher = self.create_publisher(String, topic_name, 10)
        self.timer = self.create_timer(1.0/rate, self.timer_callback)
        self.counter = 0
        
        self.get_logger().info(f"Publisher started on '{topic_name}' at {rate} Hz")

    def timer_callback(self):
        msg = String()
        msg.data = f"{self.message_prefix} World! Count: {self.counter}"
        self.publisher.publish(msg)
        self.get_logger().info(f"Published: {msg.data}")
        self.counter += 1

def main(args=None):
    rclpy.init(args=args)
    publisher = Publisher()
    rclpy.spin(publisher)
    publisher.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()