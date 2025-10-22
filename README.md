# driverless_ws_ros2_fake_perception

Summary

This workspace executes a complete perception → geometry → planning → control pipeline for a Formula Student Driverless simulator.
The YOLO-based perception was replaced with a Fake Perception Node that simply publishes simulated cone coordinates, allowing fast testing without the burden of a vision model.

The robot drives between blue (left) and yellow (right) cones along a smooth, generated midline using a Pure Pursuit controller.

+--------------------+
| Gazebo Harmonic    |
|  Blue/Yellow Cones |
+---------+----------+
          |
          v
+--------------------+
| Fake Perception    |
| Publishes cone pts |
|  /cones/blue       |
|  /cones/yellow     |
+---------+----------+
          |
          v
+--------------------+
| Midline Estimator  |
|  Generates center  |
|  /midline          |
+---------+----------+
          |
          v
+--------------------+
| Path Planner       |
|  Pure Pursuit      |
|  /cmd_vel          |
+---------+----------+
          |
          v
+--------------------+
| Gazebo Robot       |
| Differential Drive |
+--------------------+


| Package             | Function                                                             | Topics                         |
| ------------------- | -------------------------------------------------------------------- | ------------------------------ |
| `fake_perception`   | Publishes artificial blue/yellow cone points around a circular track | `/cones/blue`, `/cones/yellow` |
| `midline_estimator` | Computes and publishes midline using averaged cone coordinates       | `/midline`                     |
| `path_planner`      | Uses Pure Pursuit controller to follow midline                       | `/cmd_vel`                     |
| `driverless_sim`    | Contains URDF, world, and launch files                               | —                              |
| `eval`              | Scripts for detection & navigation evaluation                        | —                              |

 Essential Components
Fake Perception Node

Publishes synthetic cone detections at a frequency of 2 Hz.

Mimics the output of the YOLOv8 detection node.

The parameters track_radius, cone_spacing, and update_rate are adjustable.

Midline Estimator

Subscribes to /cones/blue and /cones/yellow.

Finds the midpoint of left and right boundaries.

Publishes /midline as a visualization_msgs/Marker.

Path Planner (Controller)

Utilizes Pure Pursuit [1].

Constant linear velocity =1 m/s.

The angular velocity is computed by the lookahead curvature.

Driverless Sim

Gazebo Harmonic world, closed_track.sdf.

Minimal URDF robot: simple_car.urdf.xacro.

The launch file spins up all 3 nodes.

Installation
Prerequisites

Ubuntu 24.04

ROS 2 Jazzy Jalisco

Gazebo Harmonic service

Install the needed packages:

sudo apt update
sudo apt install ros-jazzy-gazebo-ros-pkgs python3-colcon-common-extensions
pip install numpy matplotlib

Build Instructions
cd ~/driverless_ws_ros2_fake_perception
source /opt/ros/jazzy/setup.bash
colcon build --symlink-install
source install/setup.bash

ros2 launch driverless_sim simulation.launch.py

Evaluation
Detection Evaluation (eval/detection_eval.ipynb)

Evaluates YOLOv8 model performance using best.pt:

python3 src/eval/eval/detection_eval.py


Outputs mAP, precision, recall, FPS, and visualization.
Results are saved in eval_results/detection_metrics.txt.

Navigation Evaluation (eval/nav_eval.py)

Computes mean lateral error and path smoothness from recorded trajectory:

python3 src/eval/eval/nav_eval.py

Example Workflow
# Build workspace
colcon build --symlink-install

# Source
source install/setup.bash

# Run simulation
ros2 launch driverless_sim simulation.launch.py

# Evaluate navigation
python3 src/eval/eval/nav_eval.py