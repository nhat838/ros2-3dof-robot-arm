from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    gazebo_pkg = get_package_share_directory('robot_arm_gazebo')
    desc_pkg = get_package_share_directory('robot_arm_description')
    gazebo = IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(gazebo_pkg, 'launch', 'gazebo.launch.py')))
    rviz = Node(package='rviz2', executable='rviz2', arguments=['-d', os.path.join(desc_pkg, 'rviz', 'robot.rviz')], parameters=[{'use_sim_time': True}], output='screen')
    return LaunchDescription([gazebo, TimerAction(period=3.0, actions=[rviz])])
