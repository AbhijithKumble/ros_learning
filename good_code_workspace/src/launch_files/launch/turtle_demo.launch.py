from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='turtlesim',
            executable='turtlesim_node',
            name='turtlesim'
        ),
        Node(
            package='param_nodes',
            executable='turtle_controller',
            name='turtle_controller',
            parameters=[{
                'topic_name': '/turtle1/cmd_vel',
                'linear_speed': 2.0,
                'angular_speed': 1.0,
                'publish_rate': 10.0,
                'movement_pattern': 'circle'
            }]
        )
    ])