#!/usr/bin/env python3
import math
import time
from pathlib import Path
from threading import Lock

import cv2
import numpy as np
import rclpy
from geometry_msgs.msg import Twist
from rclpy.callback_groups import MutuallyExclusiveCallbackGroup, ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from std_msgs.msg import Bool


class VisionControlNode(Node):
    def __init__(self):
        super().__init__('vision_control_node')
        self.declare_parameter('video_path', 'sample_path.mp4')
        self.declare_parameter('max_linear_vel', 0.5)
        self.declare_parameter('max_angular_vel', 0.8)

        self.max_linear_vel = float(self.get_parameter('max_linear_vel').value)
        self.max_angular_vel = float(self.get_parameter('max_angular_vel').value)
        if self.max_linear_vel < 0.0:
            raise ValueError('max_linear_vel must be non-negative')
        if self.max_angular_vel <= 0.0:
            raise ValueError('max_angular_vel must be positive')

        video_path = Path(self.get_parameter('video_path').value).expanduser()
        if not video_path.is_absolute() and not video_path.is_file():
            video_path = Path(__file__).resolve().parent / video_path
        self.cap = cv2.VideoCapture(str(video_path))
        if not self.cap.isOpened():
            self.cap.release()
            raise RuntimeError(f'Unable to open video file: {video_path}')

        self.cmd_pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.manual_override = False
        self.filtered_cx = None
        self._state_lock = Lock()
        self._last_frame_processed = time.monotonic()
        self._watchdog_tripped = False
        self._video_callback_group = MutuallyExclusiveCallbackGroup()
        self._control_callback_group = ReentrantCallbackGroup()
        self.manual_override_sub = self.create_subscription(
            Bool,
            '/manual_override',
            self.manual_override_callback,
            10,
            callback_group=self._control_callback_group,
        )
        self.frame_timer = self.create_timer(
            1.0 / 30.0,
            self.process_frame,
            callback_group=self._video_callback_group,
        )
        self.watchdog_timer = self.create_timer(
            0.05,
            self.watchdog_callback,
            callback_group=self._control_callback_group,
        )

    def publish_zero(self):
        self.cmd_pub.publish(Twist())

    def manual_override_callback(self, msg):
        with self._state_lock:
            self.manual_override = msg.data
            if msg.data:
                self.filtered_cx = None
                self.publish_zero()

    def process_frame(self):
        ret, frame = self.cap.read()
        if not ret:
            return

        width = frame.shape[1]
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, np.array([35, 60, 60]), np.array([85, 255, 255]))
        moments = cv2.moments(mask)

        with self._state_lock:
            self._last_frame_processed = time.monotonic()
            self._watchdog_tripped = False
            if self.manual_override or moments['m00'] <= 500:
                self.filtered_cx = None
                self.publish_zero()
                return

            cx = moments['m10'] / moments['m00']
            if self.filtered_cx is None:
                self.filtered_cx = cx
            else:
                self.filtered_cx = 0.3 * cx + 0.7 * self.filtered_cx

            error = (self.filtered_cx - width / 2.0) / (width / 2.0)
            if abs(error) <= 0.05:
                angular = 0.0
            else:
                effective_error = math.copysign(
                    (abs(error) - 0.05) / (1.0 - 0.05),
                    error,
                )
                angular = -float(np.clip(1.2 * effective_error, -1.0, 1.0))
                angular *= self.max_angular_vel
                angular = float(np.clip(angular, -0.8, 0.8))

            linear = self.max_linear_vel * max(
                0.2,
                1.0 - abs(angular) / self.max_angular_vel,
            )
            cmd = Twist()
            cmd.linear.x = float(np.clip(linear, 0.0, 0.5))
            cmd.angular.z = angular
            self.cmd_pub.publish(cmd)

    def watchdog_callback(self):
        with self._state_lock:
            if time.monotonic() - self._last_frame_processed < 0.4:
                return
            self.publish_zero()
            if not self._watchdog_tripped:
                self.get_logger().warning(
                    'No frame processed for 0.4 seconds; publishing zero Twist'
                )
                self._watchdog_tripped = True


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = None
    executor = None
    try:
        node = VisionControlNode()
        executor = MultiThreadedExecutor(num_threads=3)
        executor.add_node(node)
        executor.spin()
    except KeyboardInterrupt:
        if node is not None and rclpy.ok():
            node.publish_zero()
    finally:
        if executor is not None:
            executor.shutdown()
        if node is not None:
            node.cap.release()
            node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
