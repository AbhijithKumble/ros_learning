from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os

def generate_launch_description():
    config_file = os.path.join(
        get_package_share_directory('launch_files'),
        'config',
        'demo_params.yaml'
    )
    
    return LaunchDescription([
        Node(
            package='param_nodes',
            executable='add_service',
            name='addition_service',
            parameters=[config_file]
        ),
        Node(
            package='param_nodes',
            executable='add_client',
            name='addition_client',
            parameters=[config_file]
        ),
        Node(
            package='param_nodes',
            executable='circle_service',
            name='circle_service',
            parameters=[config_file]
        ),
        Node(
            package='param_nodes',
            executable='circle_client',
            name='circle_client',
            parameters=[config_file]
        ),
        Node(
            package='param_nodes',
            executable='publisher',
            name='publisher',
            parameters=[config_file]
        ),
        Node(
            package='param_nodes',
            executable='subscriber',
            name='subscriber',
            parameters=[config_file]
        )
    ])