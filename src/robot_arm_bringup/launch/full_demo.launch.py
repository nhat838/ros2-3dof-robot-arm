from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    bringup = get_package_share_directory('robot_arm_bringup')
    sim = IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'sim.launch.py')))
    moveit = IncludeLaunchDescription(PythonLaunchDescriptionSource(os.path.join(bringup, 'launch', 'moveit.launch.py')))
    return LaunchDescription([sim, TimerAction(period=6.0, actions=[moveit])])
