from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='param_nodes',
            executable='circle_service',
            name='circle_service',
            parameters=[{
                'service_name': 'check_point_in_circle'
            }]
        ),
        Node(
            package='param_nodes',
            executable='circle_client',
            name='circle_client',
            parameters=[{
                'service_name': 'check_point_in_circle',
                'center_x': 0,
                'center_y': 0,
                'radius': 10,
                'point_x': 6,
                'point_y': 8
            }]
        )
    ])