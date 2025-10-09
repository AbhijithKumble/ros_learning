import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Subscriber(Node):
    def __init__(self):
        super().__init__("subscriber")
        
        # Declare parameters
        self.declare_parameter("topic_name", "chatter")
        self.declare_parameter("log_received", True)
        
        # Get parameters
        topic_name = self.get_parameter("topic_name").get_parameter_value().string_value
        self.log_received = self.get_parameter("log_received").get_parameter_value().bool_value
        
        self.subscription = self.create_subscription(String, topic_name, self.callback, 10)
        self.get_logger().info(f"Subscriber started on '{topic_name}'")

    def callback(self, msg):
        if self.log_received:
            self.get_logger().info(f"Received: {msg.data}")

def main(args=None):
    rclpy.init(args=args)
    subscriber = Subscriber()
    rclpy.spin(subscriber)
    subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()