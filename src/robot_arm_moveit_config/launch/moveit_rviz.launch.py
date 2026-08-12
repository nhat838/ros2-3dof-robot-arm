from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    cfg = (MoveItConfigsBuilder('three_dof_arm', package_name='robot_arm_moveit_config')
           .robot_description(file_path='config/three_dof_arm.urdf.xacro')
           .robot_description_semantic(file_path='config/three_dof_arm.srdf')
           .robot_description_kinematics(file_path='config/kinematics.yaml')
           .joint_limits(file_path='config/joint_limits.yaml')
           .trajectory_execution(file_path='config/moveit_controllers.yaml')
           .planning_pipelines(pipelines=['ompl']).to_moveit_configs())
    pkg = get_package_share_directory('robot_arm_moveit_config')
    return LaunchDescription([
        Node(package='rviz2', executable='rviz2', name='moveit_rviz', output='screen',
             arguments=['-d', os.path.join(pkg, 'rviz', 'moveit.rviz')],
             parameters=[cfg.robot_description, cfg.robot_description_semantic, cfg.robot_description_kinematics, cfg.planning_pipelines, {'use_sim_time': True}])
    ])
