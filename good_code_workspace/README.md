# Good Code Workspace

This workspace demonstrates ROS2 best practices with parameterized nodes and launch files.

## Packages

- **custom_interfaces**: Service definitions for AddTwoInts and CirclePointCheck
- **param_nodes**: Parameterized nodes for services, pub/sub, and turtle control
- **launch_files**: Launch files and parameter configurations

## Build and Run

```bash
# Build workspace
colcon build
source install/setup.bash

# Run individual demos
ros2 launch launch_files addition_demo.launch.py
ros2 launch launch_files circle_demo.launch.py
ros2 launch launch_files pubsub_demo.launch.py
ros2 launch launch_files turtle_demo.launch.py

# Run all demos with parameter file
ros2 launch launch_files all_demos.launch.py
```

## Parameter Examples

```bash
# Run with custom parameters
ros2 run param_nodes add_client --ros-args -p num_a:=100 -p num_b:=200

# Check parameters
ros2 param list
ros2 param get /addition_client num_a
```

## Features

- All nodes use parameters for configuration
- Launch files for easy deployment
- Parameter files for complex configurations
- Service clients with iteration counting
- Turtle controller with movement patterns
- Publisher/subscriber with configurable topics