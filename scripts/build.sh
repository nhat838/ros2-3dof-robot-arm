#!/usr/bin/env bash
set -euo pipefail
source /opt/ros/humble/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install
echo "Run: source install/setup.bash"
