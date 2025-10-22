from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        # Gazebo
        Node(
            package='gazebo_ros',
            executable='gzserver',
            arguments=['-r', 'src/driverless_sim/worlds/closed_track.sdf'],
            output='screen'
        ),
        Node(
            package='gazebo_ros',
            executable='gzclient',
            output='screen'
        ),
        # Fake Perception Node
        Node(
            package='fake_perception',
            executable='fake_cone_publisher',
            output='screen'
        ),
        Node(
            package='midline_estimator',
            executable='midline_node',
            output='screen'
        ),
        Node(
            package='path_planner',
            executable='pure_pursuit_node',
            output='screen'
        ),
    ])
