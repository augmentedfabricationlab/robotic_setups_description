# VOGUI XL description for ROS 2 Jazzy

Build just this subtree on Ubuntu 24.04 with ROS 2 Jazzy, ament, colcon, curl and `ros-jazzy-ur-description` installed.

```bash
source /opt/ros/jazzy/setup.bash
colcon build --base-paths ros2 --packages-select afab_vogui_description
source install/local_setup.bash
ros2 pkg prefix --share afab_vogui_description
```

The ROS 1 packages elsewhere in this branch are retained for history. Use the original default branch for catkin.

## What the package supplies

- `urdf/rbvogui_xl.urdf` contains the 44-link deployed model rooted at `robot_base_footprint`. Hardware interfaces, drivers and controller settings are excluded.
- `config/` holds the arm planning group, named states, collision exclusions, KDL configuration and joint limits. The full model mounts the arm on the lift, so the redundant arm-only virtual joint was omitted.
- The model expects 15 joint values from the three publishers sharing `/robot/joint_states`. Only the six arm joints are planned. No process in this package communicates with hardware.

## Mesh sources

The installed [UR description](https://github.com/UniversalRobots/Universal_Robots_ROS2_Description) supplies the UR20. [Robotnik description](https://github.com/RobotnikAutomation/robotnik_description/tree/91f590d1d194d75f9c110bcc63b7ab66501b3774) and [Robotnik sensors](https://github.com/RobotnikAutomation/robotnik_sensors/tree/0b86070f82b588cae5dd3abfe36fb6e478b7807e) supply the remaining geometry and textures. The wheel is pinned by Git blob ID. See [the complete file list](rbvogui_xl_ur20_liftkit/meshes.lock). Vendor files retain their upstream terms.

Configuration downloads missing files to `~/.cache/afab/vogui`, verifies SHA-256 and copies only listed files into the build. The installed URDF resolves Robotnik resources using this package. Pass `--cmake-args -DAFAB_MESH_CACHE=/path/to/cache` for a prefilled cache with the same layout.

## Use for visualization and planning only

The deployed lift joint has a zero origin and 0–0.700 m limits. The reported joint height can exceed the travel reading. Preserve both measurements until the lift reference has been confirmed. No calibration, tool clearance or surrounding workcell is certified by this model. When changing the snapshot, check link origins, names, limits, passive joints and collision exceptions together. Rebuild and test the arm plan before updating a downstream pin.
