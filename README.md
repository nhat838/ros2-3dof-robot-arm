# ROS 2 3-DOF Robot Arm

Mô phỏng cánh tay robot **3 bậc tự do + gripper 2 ngón** trên **ROS 2 Humble / Ubuntu 22.04**, Gazebo Classic, RViz2, ros2_control và MoveIt 2.

## Kiến trúc

```text
ros2_3dof_robot_arm/
├── src/
│   ├── robot_arm_description/   # URDF/Xacro, hình học, TF, RViz
│   ├── robot_arm_control/       # ros2_control + controller YAML
│   ├── robot_arm_gazebo/        # world, spawn robot, vật để gắp
│   ├── robot_arm_moveit_config/ # SRDF, IK, planning, MoveIt
│   ├── robot_arm_pick_place/    # node điều khiển gắp/thả
│   └── robot_arm_bringup/       # launch ghép toàn hệ thống
├── scripts/
├── docs/
└── .github/workflows/
```

## Robot

Arm có 3 khớp quay:
- `joint1`: quay đế quanh trục Z.
- `joint2`: shoulder pitch.
- `joint3`: elbow pitch.

Gripper có 2 khớp trượt:
- `left_finger_joint`
- `right_finger_joint`

Hai khớp gripper không tính vào 3 DOF của cánh tay.

## Yêu cầu

- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Classic 11
- ros2_control / ros2_controllers
- gazebo_ros2_control
- MoveIt 2
- colcon / rosdep / xacro

Cài dependency sau khi đã cài ROS 2 Humble:

```bash
./scripts/install_deps.sh
```

## Build

```bash
mkdir -p ~/robot_arm_ws/src
cd ~/robot_arm_ws/src
git clone https://github.com/nhat838/ros2-3dof-robot-arm.git ros2_3dof_robot_arm
cd ..
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
source install/setup.bash
```

> Repo này chứa các package ROS ở thư mục `src/`, vì vậy có thể clone nguyên repo vào `~/robot_arm_ws/` rồi build, hoặc copy các package con vào workspace khác.

## Chạy mô phỏng Gazebo + RViz

```bash
source /opt/ros/humble/setup.bash
source ~/robot_arm_ws/install/setup.bash
ros2 launch robot_arm_bringup sim.launch.py
```

## Chạy MoveIt

Terminal khác:

```bash
source /opt/ros/humble/setup.bash
source ~/robot_arm_ws/install/setup.bash
ros2 launch robot_arm_bringup moveit.launch.py
```

## Chạy demo gắp/thả theo joint trajectory

Sau khi Gazebo và controller đã chạy:

```bash
ros2 run robot_arm_pick_place pick_place_demo
```

Node demo thực hiện: HOME → mở kẹp → tiếp cận → hạ xuống → đóng kẹp → nâng → quay sang vị trí đặt → mở kẹp → HOME. Các góc nằm trong `robot_arm_pick_place/pick_place_demo.py` để dễ tinh chỉnh theo vị trí vật.

## Kiểm tra controller

```bash
ros2 control list_controllers
ros2 topic echo /joint_states
```

Kỳ vọng:

```text
joint_state_broadcaster  active
arm_controller           active
gripper_controller       active
```

## Điều khiển arm thủ công

```bash
ros2 action send_goal /arm_controller/follow_joint_trajectory \
  control_msgs/action/FollowJointTrajectory \
  "{trajectory: {joint_names: [joint1, joint2, joint3], points: [{positions: [0.0, 0.4, -0.8], time_from_start: {sec: 3}}]}}"
```

## Điều khiển gripper

Mở:

```bash
ros2 action send_goal /gripper_controller/follow_joint_trajectory \
  control_msgs/action/FollowJointTrajectory \
  "{trajectory: {joint_names: [left_finger_joint, right_finger_joint], points: [{positions: [0.03, 0.03], time_from_start: {sec: 1}}]}}"
```

Đóng:

```bash
ros2 action send_goal /gripper_controller/follow_joint_trajectory \
  control_msgs/action/FollowJointTrajectory \
  "{trajectory: {joint_names: [left_finger_joint, right_finger_joint], points: [{positions: [0.0, 0.0], time_from_start: {sec: 1}}]}}"
```

## Lộ trình phát triển

1. Kiểm tra URDF/TF trong RViz.
2. Spawn robot vào Gazebo.
3. Test từng joint với ros2_control.
4. Test mở/đóng gripper.
5. Tinh chỉnh friction, effort và collision để giữ vật.
6. Dùng MoveIt để planning.
7. Chuyển demo từ joint target sang Cartesian target / IK.
8. Thêm camera hoặc perception nếu muốn gắp vật tự động.

## Ghi chú về gắp vật

Gazebo mô phỏng tiếp xúc vật lý. Nếu vật trượt khỏi gripper, hãy tinh chỉnh `mu1`, `mu2`, khối lượng vật, kích thước collision và effort của finger joint. Đây là phần thường cần hiệu chỉnh theo mô hình thực tế.
