from launch import LaunchDescription
from launch_ros.actions import Node
from moveit_configs_utils import MoveItConfigsBuilder


def generate_launch_description():
    moveit_config = (
        MoveItConfigsBuilder('three_dof_arm', package_name='robot_arm_moveit_config')
        .robot_description(file_path='config/three_dof_arm.urdf.xacro')
        .robot_description_semantic(file_path='config/three_dof_arm.srdf')
        .robot_description_kinematics(file_path='config/kinematics.yaml')
        .joint_limits(file_path='config/joint_limits.yaml')
        .trajectory_execution(file_path='config/moveit_controllers.yaml')
        .planning_pipelines(pipelines=['ompl'])
        .to_moveit_configs()
    )
    return LaunchDescription([
        Node(package='moveit_ros_move_group', executable='move_group', output='screen', parameters=[moveit_config.to_dict(), {'use_sim_time': True}])
    ])
