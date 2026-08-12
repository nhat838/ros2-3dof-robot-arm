from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import Command
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    gazebo_pkg = get_package_share_directory('gazebo_ros')
    pkg = get_package_share_directory('robot_arm_gazebo')
    desc_pkg = get_package_share_directory('robot_arm_description')
    world = os.path.join(pkg, 'worlds', 'pick_place.world')
    xacro_file = os.path.join(desc_pkg, 'urdf', 'robot_arm.urdf.xacro')
    robot_description = ParameterValue(Command(['xacro ', xacro_file, ' use_sim:=true']), value_type=str)

    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(gazebo_pkg, 'launch', 'gazebo.launch.py')),
        launch_arguments={'world': world, 'verbose': 'false'}.items(),
    )
    rsp = Node(package='robot_state_publisher', executable='robot_state_publisher', parameters=[{'robot_description': robot_description, 'use_sim_time': True}])
    spawn = Node(package='gazebo_ros', executable='spawn_entity.py', arguments=['-entity', 'three_dof_arm', '-topic', 'robot_description', '-x', '0', '-y', '0', '-z', '0.38'], output='screen')

    jsb = Node(package='controller_manager', executable='spawner', arguments=['joint_state_broadcaster', '--controller-manager', '/controller_manager'], output='screen')
    arm = Node(package='controller_manager', executable='spawner', arguments=['arm_controller', '--controller-manager', '/controller_manager'], output='screen')
    grip = Node(package='controller_manager', executable='spawner', arguments=['gripper_controller', '--controller-manager', '/controller_manager'], output='screen')

    return LaunchDescription([gazebo, rsp, spawn, TimerAction(period=4.0, actions=[jsb]), TimerAction(period=5.0, actions=[arm, grip])])
