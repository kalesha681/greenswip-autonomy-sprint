from pathlib import Path
import sys

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ros2launch.api import launch_a_launch_file


def generate_launch_description():
    project_dir = Path(__file__).resolve().parents[1]
    rviz_config = project_dir / 'rviz' / 'module_a.rviz'

    return LaunchDescription([
        DeclareLaunchArgument('rviz', default_value='false'),
        ExecuteProcess(
            cmd=['python3', str(project_dir / 'launch' / 'mock_sensors_runner.py')],
            output='screen',
        ),
        # FIX 5: Connect the IMU sensor frame to the robot base.
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            arguments=[
                '--x', '0', '--y', '0', '--z', '0.05',
                '--roll', '0', '--pitch', '0', '--yaw', '0',
                '--frame-id', 'base_link', '--child-frame-id', 'imu_link',
            ],
            output='screen',
        ),
        Node(
            package='robot_localization',
            executable='ekf_node',
            name='ekf_filter_node',
            parameters=[str(project_dir / 'ekf_fixed.yaml')],
            output='screen',
        ),
        Node(
            package='rviz2',
            executable='rviz2',
            arguments=['-d', str(rviz_config)],
            condition=IfCondition(LaunchConfiguration('rviz')),
            output='screen',
        ),
    ])


if __name__ == '__main__':
    raise SystemExit(launch_a_launch_file(
        launch_file_path=str(Path(__file__).resolve()),
        launch_file_arguments=sys.argv[1:],
    ))
