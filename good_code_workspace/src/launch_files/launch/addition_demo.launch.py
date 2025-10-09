from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='param_nodes',
            executable='add_service',
            name='addition_service',
            parameters=[{
                'service_name': 'add_two_ints',
                'delay_seconds': 2.0
            }]
        ),
        Node(
            package='param_nodes',
            executable='add_client',
            name='addition_client',
            parameters=[{
                'service_name': 'add_two_ints',
                'num_a': 10,
                'num_b': 15,
                'show_iterations': True
            }]
        )
    ])