from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='param_nodes',
            executable='publisher',
            name='publisher',
            parameters=[{
                'topic_name': 'demo_topic',
                'message_prefix': 'ROS2 Demo',
                'publish_rate': 2.0
            }]
        ),
        Node(
            package='param_nodes',
            executable='subscriber',
            name='subscriber',
            parameters=[{
                'topic_name': 'demo_topic',
                'log_received': True
            }]
        )
    ])