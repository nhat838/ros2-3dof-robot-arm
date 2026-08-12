import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from control_msgs.action import FollowJointTrajectory
from trajectory_msgs.msg import JointTrajectoryPoint


class PickPlaceDemo(Node):
    def __init__(self):
        super().__init__('pick_place_demo')
        self.arm = ActionClient(self, FollowJointTrajectory, '/arm_controller/follow_joint_trajectory')
        self.gripper = ActionClient(self, FollowJointTrajectory, '/gripper_controller/follow_joint_trajectory')

    def send(self, client, joint_names, positions, duration=2.0):
        if not client.wait_for_server(timeout_sec=10.0):
            raise RuntimeError('Controller action server is not available')
        goal = FollowJointTrajectory.Goal()
        goal.trajectory.joint_names = joint_names
        point = JointTrajectoryPoint()
        point.positions = [float(v) for v in positions]
        point.time_from_start.sec = int(duration)
        point.time_from_start.nanosec = int((duration - int(duration)) * 1e9)
        goal.trajectory.points = [point]
        future = client.send_goal_async(goal)
        rclpy.spin_until_future_complete(self, future)
        handle = future.result()
        if handle is None or not handle.accepted:
            raise RuntimeError('Trajectory goal rejected')
        result_future = handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        return result_future.result()

    def arm_to(self, q, t=2.5):
        self.get_logger().info(f'Arm -> {q}')
        self.send(self.arm, ['joint1', 'joint2', 'joint3'], q, t)

    def gripper_to(self, width, t=1.0):
        self.get_logger().info(f'Gripper -> {width:.3f} m')
        self.send(self.gripper, ['left_finger_joint', 'right_finger_joint'], [width, width], t)

    def run(self):
        # Preset sequence. Tune these values after observing the robot in Gazebo.
        home = [0.0, 0.20, -0.40]
        pre_grasp = [0.0, 0.55, -1.05]
        grasp = [0.0, 0.80, -1.20]
        lift = [0.0, 0.50, -1.00]
        pre_place = [1.15, 0.50, -1.00]
        place = [1.15, 0.78, -1.18]

        self.arm_to(home)
        self.gripper_to(0.030)
        self.arm_to(pre_grasp)
        self.arm_to(grasp, 1.5)
        self.gripper_to(0.000, 1.2)
        time.sleep(0.4)
        self.arm_to(lift, 1.8)
        self.arm_to(pre_place, 2.5)
        self.arm_to(place, 1.5)
        self.gripper_to(0.030, 1.0)
        time.sleep(0.3)
        self.arm_to(pre_place, 1.5)
        self.arm_to(home, 2.5)
        self.get_logger().info('Pick-and-place sequence completed.')


def main(args=None):
    rclpy.init(args=args)
    node = PickPlaceDemo()
    try:
        node.run()
    except Exception as exc:
        node.get_logger().error(str(exc))
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
