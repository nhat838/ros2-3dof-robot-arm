# Architecture

```text
                 +----------------------+
                 |     RViz / MoveIt    |
                 +----------+-----------+
                            | trajectory
                            v
                 +----------------------+
                 |  ros2_control stack  |
                 | arm + gripper ctrl   |
                 +----------+-----------+
                            | commands/state
                            v
+----------------+   +----------------------+
| robot model    |-->| Gazebo + physics     |
| URDF / Xacro   |   | contacts + friction  |
+----------------+   +----------+-----------+
                            | joint_states
                            v
                 +----------------------+
                 | robot_state_publisher|
                 +----------+-----------+
                            | TF
                            v
                           RViz
```

## Module boundaries

- `robot_arm_description`: chỉ mô tả robot, không chứa logic gắp.
- `robot_arm_control`: controller và ros2_control config.
- `robot_arm_gazebo`: môi trường vật lý, world, spawn.
- `robot_arm_moveit_config`: motion planning / IK / collision planning.
- `robot_arm_pick_place`: logic nhiệm vụ.
- `robot_arm_bringup`: launch orchestration.
