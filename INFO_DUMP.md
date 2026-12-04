# INFO DUMP

## ENV

### Project folder

Absolute path: /home/tobi/Documents/Greenswip_autonomy_sprint

#### ls -la
```text
total 316
drwxrwxr-x  2 tobi tobi   4096 Dec  1 12:34 .
drwxr-xr-x 18 tobi tobi   4096 Dec  4 17:34 ..
-rw-rw-r--  1 tobi tobi    658 Nov 30 12:33 ekf_buggy.yaml
-rw-rw-r--  1 tobi tobi   4192 Dec  4 10:13 mock_nav2_server.py
-rw-rw-r--  1 tobi tobi   2003 Nov 30 12:34 mock_sensors.py
-rw-rw-r--  1 tobi tobi    397 Nov 30 12:34 nav2_commander_task.py
-rw-rw-r--  1 tobi tobi    244 Nov 30 12:33 nav2_params_snippet.yaml
-rw-rw-r--  1 tobi tobi 284577 Dec  1 12:24 sample_path.mp4
-rw-rw-r--  1 tobi tobi   1338 Dec  1 12:24 Vision_control_starter.py
```
### cat /etc/os-release | head -5
```text
PRETTY_NAME="Ubuntu 22.04.5 LTS"
NAME="Ubuntu"
VERSION_ID="22.04"
VERSION="22.04.5 LTS (Jammy Jellyfish)"
VERSION_CODENAME=jammy
```

### echo $ROS_DISTRO ; printenv | grep -i ros
```text
humble
ROS_VERSION=2
ROS_PYTHON_VERSION=3
SSH_ASKPASS=/snap/code/282/usr/share/code/resources/app/node_modules.asar.unpacked/@microsoft/copilot-sdk-linux-x64/prebuilds/linux-x64/copilot-runtime
AMENT_PREFIX_PATH=/home/tobi/pico_mujoco_ws/install/whycode:/home/tobi/pico_mujoco_ws/install/swift_pico:/home/tobi/pico_mujoco_ws/install/whycode_interfaces:/home/tobi/pico_mujoco_ws/install/swift_pico_description:/home/tobi/pico_mujoco_ws/install/rotors_swift_interface:/home/tobi/pico_mujoco_ws/install/swift_msgs:/home/tobi/pico_mujoco_ws/install/rotors_swift_gazebo:/home/tobi/pico_mujoco_ws/install/rotors_swift_description:/home/tobi/pico_mujoco_ws/install/rotors_control:/home/tobi/pico_mujoco_ws/install/pid_tune:/home/tobi/pico_mujoco_ws/install/mav_comm:/home/tobi/pico_mujoco_ws/install/mav_system_msgs:/home/tobi/pico_mujoco_ws/install/mav_state_machine_msgs:/home/tobi/pico_mujoco_ws/install/mav_planning_msgs:/home/tobi/pico_mujoco_ws/install/mav_msgs:/home/tobi/pico_mujoco_ws/install/error_msg:/home/tobi/pico_mujoco_ws/install/controller_msg:/home/tobi/turtlesim_ws/install/kd_task_0:/home/tobi/turtlesim_ws/install/turtlesim:/opt/ros/humble
GIT_ASKPASS=/snap/code/282/usr/share/code/resources/app/node_modules.asar.unpacked/@microsoft/copilot-sdk-linux-x64/prebuilds/linux-x64/copilot-runtime
GAZEBO_RESOURCE_PATH=/opt/ros/humble/share/turtlebot3_gazebo:
PYTHONPATH=/home/tobi/pico_mujoco_ws/install/whycode_interfaces/local/lib/python3.10/dist-packages:/home/tobi/pico_mujoco_ws/install/swift_msgs/local/lib/python3.10/dist-packages:/home/tobi/pico_mujoco_ws/install/mav_planning_msgs/local/lib/python3.10/dist-packages:/home/tobi/pico_mujoco_ws/install/mav_msgs/local/lib/python3.10/dist-packages:/home/tobi/pico_mujoco_ws/install/error_msg/local/lib/python3.10/dist-packages:/home/tobi/pico_mujoco_ws/install/controller_msg/local/lib/python3.10/dist-packages:/home/tobi/turtlesim_ws/install/kd_task_0/lib/python3.10/site-packages:/home/tobi/turtlesim_ws/install/turtlesim/local/lib/python3.10/dist-packages:/opt/ros/humble/lib/python3.10/site-packages:/opt/ros/humble/local/lib/python3.10/dist-packages
SUDO_ASKPASS=/snap/code/282/usr/share/code/resources/app/node_modules.asar.unpacked/@microsoft/copilot-sdk-linux-x64/prebuilds/linux-x64/copilot-runtime
LD_LIBRARY_PATH=/home/tobi/pico_mujoco_ws/install/whycode_interfaces/lib:/home/tobi/pico_mujoco_ws/install/swift_msgs/lib:/home/tobi/pico_mujoco_ws/install/rotors_control/lib:/home/tobi/pico_mujoco_ws/install/mav_system_msgs/lib:/home/tobi/pico_mujoco_ws/install/mav_state_machine_msgs/lib:/home/tobi/pico_mujoco_ws/install/mav_planning_msgs/lib:/home/tobi/pico_mujoco_ws/install/mav_msgs/lib:/home/tobi/pico_mujoco_ws/install/error_msg/lib:/home/tobi/pico_mujoco_ws/install/controller_msg/lib:/home/tobi/turtlesim_ws/install/turtlesim/lib:/opt/ros/humble/opt/rviz_ogre_vendor/lib:/opt/ros/humble/lib/x86_64-linux-gnu:/opt/ros/humble/lib
ROS_LOCALHOST_ONLY=0
GAZEBO_MODEL_PATH=/opt/ros/humble/share/turtlebot3_gazebo/models:
PATH=/home/tobi/.local/bin:/home/tobi/.nvm/versions/node/v24.18.1/bin:/opt/ros/humble/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin:/usr/games:/usr/local/games:/snap/bin:/snap/code/282/usr/share/code/resources/app/node_modules.asar.unpacked/@vscode/ripgrep-universal/bin/linux-x64:/snap/code/282/usr/share/code/resources/app/node_modules.asar.unpacked/@microsoft/copilot-sdk-linux-x64/ripgrep/bin/linux-x64
ROS_DISTRO=humble
```

### python3 --version
```text
Python 3.10.12
```

### python3 -c "import cv2; print(cv2.__version__)"
```text
5.0.0
```

### python3 -c "import numpy; print(numpy.__version__)"
```text
2.2.6
```

### python3 -c "from nav2_simple_commander.robot_navigator import BasicNavigator; print('ok')"
```text
ok
```

### ros2 pkg list | grep -E "robot_localization|nav2_smac_planner|nav2_regulated_pure_pursuit_controller|nav2_simple_commander|tf2_ros|rviz2|cv_bridge"
```text
cv_bridge
nav2_regulated_pure_pursuit_controller
nav2_simple_commander
nav2_smac_planner
rviz2
tf2_ros
tf2_ros_py
```

### ffprobe -v error -show_entries stream=width,height,r_frame_rate,duration,nb_frames -of default=nw=1 sample_path.mp4
```text
width=640
height=480
r_frame_rate=30/1
duration=15.000000
nb_frames=450
```

### echo $DISPLAY ; echo $XDG_SESSION_TYPE
```text
:1
x11
```

#### pwd
```text
/home/tobi/Documents/Greenswip_autonomy_sprint
```

## FILES

### mock_sensors.py
```text
#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from nav_msgs.msg import Odometry
from sensor_msgs.msg import Imu
from geometry_msgs.msg import TransformStamped
from tf2_ros import StaticTransformBroadcaster


class MockSensorPublisher(Node):
    def __init__(self):
        super().__init__('mock_sensor_publisher')
        self.odom_pub = self.create_publisher(Odometry, '/wheel/odom', 10)
        self.imu_pub = self.create_publisher(Imu, '/imu/data', 10)
        self.tf_broadcaster = StaticTransformBroadcaster(self)

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = 'base_footprint'
        t.child_frame_id = 'base_link'
        t.transform.translation.z = 0.15
        t.transform.rotation.w = 1.0
        self.tf_broadcaster.sendTransform(t)

        self.t = 0.0
        self.timer = self.create_timer(0.05, self.publish_data)

    def publish_data(self):
        now = self.get_clock().now().to_msg()
        self.t += 0.05

        odom = Odometry()
        odom.header.stamp = now
        odom.header.frame_id = 'odom'
        odom.child_frame_id = 'base_footprint'
        odom.pose.pose.position.x = 2.0 * math.sin(0.2 * self.t)
        odom.pose.pose.position.y = 2.0 * (1.0 - math.cos(0.2 * self.t))
        odom.twist.twist.linear.x = 0.4
        odom.twist.twist.angular.z = 0.2
        odom.pose.covariance[0] = 0.05
        odom.pose.covariance[7] = 0.05
        odom.pose.covariance[35] = 0.02
        self.odom_pub.publish(odom)

        imu = Imu()
        imu.header.stamp = now
        imu.header.frame_id = 'imu_link'
        imu.angular_velocity.z = 0.2
        imu.linear_acceleration.x = 0.02
        imu.orientation.w = 1.0
        imu.angular_velocity_covariance[8] = 0.01
        self.imu_pub.publish(imu)


def main():
    rclpy.init()
    node = MockSensorPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()```

### ekf_buggy.yaml
```text
ekf_filter_node:
  ros__parameters:
    frequency: 30.0
    sensor_timeout: 0.01
    two_d_mode: true
    publish_tf: true

    map_frame: map
    odom_frame: odom
    base_link_frame: base_footprint
    world_frame: odom

    odom0: /wheel/odom
    odom0_config: [true,  true,  false,
                   false, false, true,
                   true,  true,  false,
                   false, false, true,
                   false, false, false]

    imu0: /imu/data
    imu0_config: [false, false, false,
                  false, false, false,
                  false, false, false,
                  false, false, true,
                  true,  false, false]```

### vision_control_starter.py (present on disk as Vision_control_starter.py)
```text
#!/usr/bin/env python3
import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Bool


class VisionControlNode(Node):
    def __init__(self):
        super().__init__('vision_control_node')
        self.declare_parameter('video_path', 'sample_path.mp4')
        self.declare_parameter('max_linear_vel', 0.5)
        self.declare_parameter('max_angular_vel', 0.8)

        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)

        video_path = self.get_parameter('video_path').value
        self.cap = cv2.VideoCapture(video_path)
        self.timer = self.create_timer(1.0 / 30.0, self.process_frame)

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        h, w, _ = frame.shape
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, np.array([35, 60, 60]), np.array([85, 255, 255]))

        moments = cv2.moments(mask)
        cmd = Twist()

        if moments['m00'] > 500:
            cx = int(moments['m10'] / moments['m00'])
            _ = cx - (w // 2)

        self.cmd_pub.publish(cmd)


def main():
    rclpy.init()
    node = VisionControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()```

### nav2_params_snippet.yaml
```text
controller_server:
  ros__parameters:
    controller_frequency: 20.0
    FollowPath:
      plugin: 

planner_server:
  ros__parameters:
    GridBased:
      plugin: 

local_costmap:
  local_costmap:
    ros__parameters:
      robot_radius: 0.22```

### nav2_commander_task.py
```text
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Bool
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator, TaskResult


def main():
    rclpy.init()
    # Implement your BasicNavigator waypoint execution and /pause_nav interrupt handler here
    rclpy.shutdown()


if __name__ == '__main__':
    main()```

### mock_nav2_server.py
```text
#!/usr/bin/env python3
import time
import ast
import yaml
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from nav2_msgs.action import FollowWaypoints
from geometry_msgs.msg import PolygonStamped, Point32, PoseStamped
from visualization_msgs.msg import Marker, MarkerArray


class MockNav2Server(Node):
    def __init__(self):
        super().__init__('mock_nav2_server')
        self.declare_parameter('params_file', 'nav2_params_snippet.yaml')
        params_path = self.get_parameter('params_file').value

        with open(params_path, 'r') as f:
            self.cfg = yaml.safe_load(f)

        self.planner = self.cfg['planner_server']['ros__parameters']['GridBased'].get('plugin', 'UNKNOWN')
        self.controller = self.cfg['controller_server']['ros__parameters']['FollowPath'].get('plugin', 'UNKNOWN')
        self.footprint_raw = self.cfg['local_costmap']['local_costmap']['ros__parameters'].get('footprint', None)

        self.get_logger().info(f'Active Planner: {self.planner}')
        self.get_logger().info(f'Active Controller: {self.controller}')
        self.get_logger().info(f'Active Footprint: {self.footprint_raw}')

        self.fp_pub = self.create_publisher(PolygonStamped, '/local_costmap/published_footprint', 10)
        self.marker_pub = self.create_publisher(MarkerArray, '/nav2_visual_markers', 10)
        self.pose_pub = self.create_publisher(PoseStamped, '/simulated_nav_pose', 10)

        self._action_server = ActionServer(
            self,
            FollowWaypoints,
            'follow_waypoints',
            execute_callback=self.execute_callback,
            goal_callback=self.goal_callback,
            cancel_callback=self.cancel_callback,
        )
        self.timer = self.create_timer(0.2, self.publish_footprint)
        self.rx, self.ry = 0.0, 0.0

    def publish_footprint(self):
        poly = PolygonStamped()
        poly.header.frame_id = 'map'
        poly.header.stamp = self.get_clock().now().to_msg()
        if self.footprint_raw:
            pts = ast.literal_eval(str(self.footprint_raw))
            for x, y in pts:
                p = Point32()
                p.x = float(x) + self.rx
                p.y = float(y) + self.ry
                poly.polygon.points.append(p)
        self.fp_pub.publish(poly)

    def goal_callback(self, goal_request):
        self.get_logger().info(f'Accepted {len(goal_request.poses)} waypoints.')
        return GoalResponse.ACCEPT

    def cancel_callback(self, goal_handle):
        self.get_logger().warn('GOAL CANCELED — RECOVERY TRIGGERED!')
        return CancelResponse.ACCEPT

    async def execute_callback(self, goal_handle):
        poses = goal_handle.request.poses
        markers = MarkerArray()
        for i, ps in enumerate(poses):
            m = Marker()
            m.header.frame_id = 'map'
            m.id = i
            m.type = Marker.SPHERE
            m.scale.x = m.scale.y = m.scale.z = 0.25
            m.color.a = 1.0
            m.color.g = 1.0
            m.pose = ps.pose
            markers.markers.append(m)
        self.marker_pub.publish(markers)

        for idx, target in enumerate(poses):
            tx, ty = target.pose.position.x, target.pose.position.y
            for _ in range(25):
                if goal_handle.is_cancel_requested:
                    goal_handle.canceled()
                    return FollowWaypoints.Result()
                self.rx += (tx - self.rx) * 0.15
                self.ry += (ty - self.ry) * 0.15
                pose_msg = PoseStamped()
                pose_msg.header.frame_id = 'map'
                pose_msg.header.stamp = self.get_clock().now().to_msg()
                pose_msg.pose.position.x = self.rx
                pose_msg.pose.position.y = self.ry
                self.pose_pub.publish(pose_msg)
                time.sleep(0.1)
            self.get_logger().info(f'Reached waypoint {idx + 1}')

        goal_handle.succeed()
        return FollowWaypoints.Result()


def main():
    rclpy.init()
    node = MockNav2Server()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()```

## BASELINE

### Process output: python3 mock_sensors.py
```text
Traceback (most recent call last):
  File "/home/tobi/Documents/Greenswip_autonomy_sprint/mock_sensors.py", line 65, in <module>
    main()
  File "/home/tobi/Documents/Greenswip_autonomy_sprint/mock_sensors.py", line 59, in main
    rclpy.spin(node)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/__init__.py", line 229, in spin
    executor.spin_once()
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 812, in spin_once
    self._spin_once_impl(timeout_sec)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 801, in _spin_once_impl
    handler, entity, node = self.wait_for_ready_callbacks(timeout_sec=timeout_sec)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 784, in wait_for_ready_callbacks
    return next(self._cb_iter)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 685, in _wait_for_ready_callbacks
    raise ExternalShutdownException()
rclpy.executors.ExternalShutdownException
```

### EKF command exit status
1

### before_ekf.log — first 40 lines
```text
Package 'robot_localization' not found
```

### before_ekf.log — 10 most frequent distinct warning/error lines
```text
```

### view_frames output
```text
[INFO] [1796386237.689914954] [view_frames]: Listening to tf data for 5.0 seconds...
[INFO] [1796386242.768561299] [view_frames]: Generating graph in frames.pdf file...
[INFO] [1796386242.774514149] [view_frames]: Result:tf2_msgs.srv.FrameGraph_Response(frame_yaml="base_link: \n  parent: 'base_footprint'\n  broadcaster: 'default_authority'\n  rate: 10000.000\n  most_recent_transform: 0.000000\n  oldest_transform: 0.000000\n  buffer_length: 0.000\n")
```

### Frames present
base_link (parent: base_footprint)
```text
frame_yaml="base_link: \n  parent: 'base_footprint'\n  broadcaster: 'default_authority'\n  rate: 10000.000\n  most_recent_transform: 0.000000\n  oldest_transform: 0.000000\n  buffer_length: 0.000\n"
```

### timeout 15 ros2 topic hz /odometry/filtered 2>&1 | tee before_hz.txt
```text
WARNING: topic [/odometry/filtered] does not appear to be published yet
```

### ros2 topic list -t
```text
/imu/data [sensor_msgs/msg/Imu]
/parameter_events [rcl_interfaces/msg/ParameterEvent]
/rosout [rcl_interfaces/msg/Log]
/tf_static [tf2_msgs/msg/TFMessage]
/wheel/odom [nav_msgs/msg/Odometry]
```

### ros2 node list
```text
/mock_sensor_publisher
/view_frames
```

### ros2 topic info /odometry/filtered -v
```text
Unknown topic '/odometry/filtered'
```

### ros2 run tf2_tools view_frames
```text
[INFO] [1796386237.689914954] [view_frames]: Listening to tf data for 5.0 seconds...
[INFO] [1796386242.768561299] [view_frames]: Generating graph in frames.pdf file...
[INFO] [1796386242.774514149] [view_frames]: Result:tf2_msgs.srv.FrameGraph_Response(frame_yaml="base_link: \n  parent: 'base_footprint'\n  broadcaster: 'default_authority'\n  rate: 10000.000\n  most_recent_transform: 0.000000\n  oldest_transform: 0.000000\n  buffer_length: 0.000\n")
```

### timeout 5 ros2 topic echo /tf_static --once
```text
Failed to create subscription: rcl node's context is invalid, at ./src/rcl/node.c:428
```

### timeout 5 ros2 topic echo /tf --once
```text
Failed to create subscription: rcl node's context is invalid, at ./src/rcl/node.c:428
```

### timeout 5 ros2 topic hz /wheel/odom
```text
```

### ros2 topic echo /wheel/odom --once
```text
header:
  stamp:
    sec: 1796386239
    nanosec: 838092962
  frame_id: odom
child_frame_id: base_footprint
pose:
  pose:
    position:
      x: 1.1127220458255667
      y: 0.33811864179967244
      z: 0.0
    orientation:
      x: 0.0
      y: 0.0
      z: 0.0
      w: 1.0
  covariance:
  - 0.05
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.05
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.02
twist:
  twist:
    linear:
      x: 0.4
      y: 0.0
      z: 0.0
    angular:
      x: 0.0
      y: 0.0
      z: 0.2
  covariance:
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
  - 0.0
---
```

### timeout 5 ros2 topic hz /imu/data
```text
average rate: 19.984
	min: 0.042s max: 0.062s std dev: 0.00364s window: 21
```

### ros2 topic echo /imu/data --once
```text
header:
  stamp:
    sec: 1796386240
    nanosec: 437728826
  frame_id: imu_link
orientation:
  x: 0.0
  y: 0.0
  z: 0.0
  w: 1.0
orientation_covariance:
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
angular_velocity:
  x: 0.0
  y: 0.0
  z: 0.2
angular_velocity_covariance:
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.01
linear_acceleration:
  x: 0.02
  y: 0.0
  z: 0.0
linear_acceleration_covariance:
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
- 0.0
---
```

### Command failures

#### ros2 topic info /odometry/filtered -v
Exit status: 1
```text
Unknown topic '/odometry/filtered'
```

#### timeout 5 ros2 topic echo /tf_static --once
Exit status: 124
```text
Failed to create subscription: rcl node's context is invalid, at ./src/rcl/node.c:428
```

#### timeout 5 ros2 topic echo /tf --once
Exit status: 124
```text
Failed to create subscription: rcl node's context is invalid, at ./src/rcl/node.c:428
```

#### timeout 5 ros2 topic hz /wheel/odom
Exit status: 124
```text
```

#### timeout 5 ros2 topic hz /imu/data
Exit status: 124
```text
average rate: 19.984
	min: 0.042s max: 0.062s std dev: 0.00364s window: 21
```

#### python3 mock_sensors.py (baseline process)
Exit status: 1
```text
Traceback (most recent call last):
  File "/home/tobi/Documents/Greenswip_autonomy_sprint/mock_sensors.py", line 65, in <module>
    main()
  File "/home/tobi/Documents/Greenswip_autonomy_sprint/mock_sensors.py", line 59, in main
    rclpy.spin(node)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/__init__.py", line 229, in spin
    executor.spin_once()
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 812, in spin_once
    self._spin_once_impl(timeout_sec)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 801, in _spin_once_impl
    handler, entity, node = self.wait_for_ready_callbacks(timeout_sec=timeout_sec)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 784, in wait_for_ready_callbacks
    return next(self._cb_iter)
  File "/opt/ros/humble/local/lib/python3.10/dist-packages/rclpy/executors.py", line 685, in _wait_for_ready_callbacks
    raise ExternalShutdownException()
rclpy.executors.ExternalShutdownException
```
