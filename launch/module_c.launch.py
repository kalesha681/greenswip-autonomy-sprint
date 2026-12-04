from pathlib import Path
import sys

from launch import LaunchDescription, LaunchService
from launch.actions import DeclareLaunchArgument, ExecuteProcess
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    project_dir = Path(__file__).resolve().parents[1]
    rviz_config = project_dir / 'rviz' / 'module_c.rviz'

    return LaunchDescription([
        DeclareLaunchArgument('rviz', default_value='false'),
        Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            arguments=[
                '--x', '0', '--y', '0', '--z', '0',
                '--roll', '0', '--pitch', '0', '--yaw', '0',
                '--frame-id', 'map', '--child-frame-id', 'odom',
            ],
            output='screen',
        ),
        ExecuteProcess(
            cmd=['python3', str(project_dir / 'mock_nav2_server_mt.py')],
            cwd=str(project_dir),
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
    launch_service = LaunchService(argv=sys.argv[1:])
    launch_service.include_launch_description(generate_launch_description())
    raise SystemExit(launch_service.run())
