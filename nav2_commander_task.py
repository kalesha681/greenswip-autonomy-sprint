#!/usr/bin/env python3
import math
import time

import rclpy
from std_msgs.msg import Bool
from geometry_msgs.msg import PoseStamped
from nav2_simple_commander.robot_navigator import BasicNavigator


def create_waypoints(nav):
    points = [(2.0, 0.0), (4.0, 1.5), (6.0, 0.0)]
    poses = []
    previous = (0.0, 0.0)
    for x, y in points:
        yaw = math.atan2(y - previous[1], x - previous[0])
        pose = PoseStamped()
        pose.header.frame_id = 'map'
        pose.header.stamp = nav.get_clock().now().to_msg()
        pose.pose.position.x = x
        pose.pose.position.y = y
        pose.pose.orientation.z = math.sin(yaw / 2.0)
        pose.pose.orientation.w = math.cos(yaw / 2.0)
        poses.append(pose)
        previous = (x, y)
    return poses


def main():
    rclpy.init()
    nav = BasicNavigator()
    state = {'mission_active': False, 'pause_requested': False}

    def pause_callback(msg):
        if msg.data and state['mission_active']:
            state['pause_requested'] = True

    pause_subscription = nav.create_subscription(
        Bool,
        '/pause_nav',
        pause_callback,
        10,
    )
    try:
        state['mission_active'] = True
        if not nav.followWaypoints(create_waypoints(nav)):
            state['mission_active'] = False
            nav.get_logger().error('FollowWaypoints goal was rejected')
            return

        cancel_deadline = None
        while not nav.isTaskComplete():
            feedback = nav.getFeedback()
            if feedback is not None:
                nav.get_logger().debug(
                    f'Following waypoint {feedback.current_waypoint}'
                )
            if state['pause_requested']:
                nav.get_logger().warn('/pause_nav True received; cancelling mission')
                cancel_deadline = time.monotonic() + 5.0
                nav.cancelTask()
                break

        if cancel_deadline is not None:
            while time.monotonic() < cancel_deadline and not nav.isTaskComplete():
                pass
            if not nav.isTaskComplete():
                nav.get_logger().error('FollowWaypoints result did not arrive within 5 seconds')

        result = nav.getResult()
        nav.get_logger().info(f'TaskResult: {result.name}')
    finally:
        state['mission_active'] = False
        nav.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()