#!/usr/bin/env python3
from pathlib import Path
import runpy

import rclpy
from rclpy.signals import SignalHandlerOptions


_rclpy_init = rclpy.init
_rclpy_spin = rclpy.spin


# Let the original main() perform its normal node/context cleanup after Ctrl-C.
def _init_without_ros_signal_handler(*args, **kwargs):
    kwargs.setdefault('signal_handler_options', SignalHandlerOptions.NO)
    return _rclpy_init(*args, **kwargs)


def _spin_until_interrupt(node, *args, **kwargs):
    try:
        return _rclpy_spin(node, *args, **kwargs)
    except KeyboardInterrupt:
        return None


rclpy.init = _init_without_ros_signal_handler
rclpy.spin = _spin_until_interrupt
runpy.run_path(str(Path(__file__).resolve().parents[1] / 'mock_sensors.py'), run_name='__main__')
