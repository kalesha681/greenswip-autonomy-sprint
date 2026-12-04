# Greenswip autonomy sprint

Tested with ROS 2 Humble from the project directory:

```bash
cd ~/Documents/Greenswip_autonomy_sprint
source /opt/ros/humble/setup.bash
```

## Module A — EKF

Start the mock sensors, static transforms, and EKF together:

```bash
python3 launch/module_a.launch.py
```

Optional RViz:

```bash
python3 launch/module_a.launch.py rviz:=true
```

Check the output rate, transform tree, and loaded parameter in another sourced terminal:

```bash
ros2 topic hz /odometry/filtered
ros2 run tf2_tools view_frames
ros2 param get /ekf_filter_node sensor_timeout
```

The fixed configuration is [ekf_fixed.yaml](./ekf_fixed.yaml); the original [ekf_buggy.yaml](./ekf_buggy.yaml) is unchanged. The launch publishes `base_link -> imu_link` at z=0.05 m. The resulting tree is `odom -> base_footprint -> base_link -> imu_link`. The supplied [mock_sensors.py](./mock_sensors.py) matches its original copy in [INFO_DUMP.md](./INFO_DUMP.md); `launch/mock_sensors_runner.py` handles launch-time Ctrl-C cleanup without modifying that provided file.

The bisect found that changing `sensor_timeout` from 0.01 to 0.1 is what lowers filtered output from about 30 to 20 Hz. Humble's filter predicts to the current timer time after a measurement gap reaches the timeout; output with a repeated measurement timestamp is suppressed. With 20 Hz sensors, 0.1 s leaves only one new output per measurement, while 0.01 s permits predictions on intermediate 30 Hz timer cycles. The installed 3.5.5 Humble source and documentation excerpts are preserved in [humble_source_evidence.log](./logs/humble_source_evidence.log); the complete staged measurements are in [bisect_summary.md](./logs/bisect_summary.md).

## Module B — vision control

Run the video controller:

```bash
python3 vision_control_starter.py
```

In another sourced terminal, observe commands:

```bash
ros2 topic echo /cmd_vel
```

In a third sourced terminal, exercise the override:

```bash
ros2 topic pub --once /manual_override std_msgs/msg/Bool "{data: true}"
ros2 topic pub --once /manual_override std_msgs/msg/Bool "{data: false}"
```

Run a fresh controller process to observe the video-end watchdog; it publishes zero commands after 0.4 seconds without a processed frame. The tested first zero followed the last nonzero by 0.445 seconds.

## Module C — mock Nav2 waypoint mission

Start the map-to-odom transform and mock Nav2 server:

```bash
python3 launch/module_c.launch.py
```

Optional RViz:

```bash
python3 launch/module_c.launch.py rviz:=true
```

In a second sourced terminal, run the waypoint client:

```bash
python3 nav2_commander_task.py
```

In a third sourced terminal, request pause while the mission is active:

```bash
ros2 topic pub --once /pause_nav std_msgs/msg/Bool "{data: true}"
```

The client sends three map-frame waypoints `(2, 0)`, `(4, 1.5)`, `(6, 0)` with tangent yaw. The configuration is in [nav2_params_snippet.yaml](./nav2_params_snippet.yaml). The demo launch uses [mock_nav2_server_mt.py](./mock_nav2_server_mt.py), not the single-threaded server, because the latter blocks its executor with `time.sleep()` and cannot process cancellation until execution finishes.

### Cancellation result and alternative server

The original mock server's execute callback sleeps synchronously on a single-threaded executor. In the recorded pause test, the client received the pause at ROS time `1796388371.798`; the server continued to waypoint 3 at `1796388375.009` (3.210 seconds later), emitted no `GOAL CANCELED` line, and the client reported `TaskResult: SUCCEEDED`. The original [mock_nav2_server.py](./mock_nav2_server.py) was not changed.

The multithreaded server uses a `MultiThreadedExecutor` and `ReentrantCallbackGroup` for the action server. In the measured test, `GOAL CANCELED` appeared 0.005 seconds after the client's pause callback, and `TaskResult: CANCELED` arrived 0.102 seconds after the callback. By comparison, the original single-threaded server continued to waypoint 3 for 3.210 seconds after the callback, emitted no `GOAL CANCELED` line, and returned `TaskResult: SUCCEEDED`. The launch already selects the tested multithreaded server; the equivalent manual setup uses three sourced terminals.

Terminal 1:

```bash
ros2 run tf2_ros static_transform_publisher --x 0 --y 0 --z 0 --roll 0 --pitch 0 --yaw 0 --frame-id map --child-frame-id odom
```

Terminal 2:

```bash
python3 mock_nav2_server_mt.py
```

Terminal 3:

```bash
python3 nav2_commander_task.py
```

Publish `/pause_nav` while the mission is active as shown above.

## Recorded verification

`/odometry/filtered` rate summaries from the captured baselines and final verified launch:

| Run | Samples | Mean rate | Min–max | Last |
| --- | ---: | ---: | ---: | ---: |
| Before, as-is | 12 | 30.010917 Hz | 29.998–30.057 Hz | 30.004 Hz |
| Before, remapped | 13 | 30.001000 Hz | 29.998–30.007 Hz | 29.998 Hz |
| After, final r6 | 18 | 29.997500 Hz | 29.980–30.000 Hz | 30.000 Hz |

Both before runs used node name `/ekf_filter_node` and loaded `sensor_timeout: 0.01`; the YAML key already matched the default node name, so remapping was not necessary. Final r6 kept `sensor_timeout: 0.01`, disabled the contradictory odometry pose-yaw and mock IMU acceleration inputs, and produced a mean yaw rate of `0.200224 rad/s`. In the final echo window, max `|delta yaw|` was `0.010108 rad` and max x/y position step was `0.020168 m`. No EKF warning or error was printed. The full before logs and all bisect output/sample values are recorded in [bisect_summary.md](./logs/bisect_summary.md).

The vision run produced linear commands in `[0.0, 0.5]` and angular commands in `[-0.8, 0.567868]`. Manual override produced sustained zero output and autonomous output resumed after it was disabled. The watchdog warning was emitted once per trip: `No frame processed for 0.4 seconds; publishing zero Twist`. The Ctrl-C observer ended with an all-zero Twist.

Raw command outputs and measurements are retained in [logs/](./logs/), including the before/after EKF rates, warning summaries, frame graph, vision behavior, and original/alternative Nav2 cancellation tests.

## Assumptions

- The footprint coordinates are relative to the robot's geometric center.
- Smac Hybrid uses the `DUBIN` motion model and forward-only planning.
- The waypoint coordinates are chosen for the mock map and are not a real-world route.
- The vision watchdog trips after 0.4 seconds without a processed frame; its 20 Hz timer can add at most 0.05 seconds.
- The vision controller uses a continuous deadband of 5% of image width.
- Regulated Pure Pursuit does not rotate in place (`use_rotate_to_heading: false`).
- The mock Nav2 server is a test harness, not a full Nav2 stack or real robot.

## Repository status

Git history/diff for the provided files cannot establish their provenance; the directory was initialized and the audit artifacts committed locally. No push was performed. `mock_nav2_server.py` has a newer observed modification time than the provided sibling files, but timestamps alone do not establish whether it was modified.
