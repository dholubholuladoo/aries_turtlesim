#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import math
import time

class TurtleShape(Node):
    def __init__(self):
        super().__init__('turtle_shape_node')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

    def move(self, linear, angular, duration):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular

        start_time = time.time()
        while time.time() - start_time < duration:
            self.publisher.publish(msg)
            time.sleep(0.1)

        self.stop()

    def stop(self):
        msg = Twist()
        self.publisher.publish(msg)

    def draw_square(self):
        for _ in range(4):
            self.move(2.0, 0.0, 1.0)
            self.move(0.0, math.pi / 2, 1.0)

    def draw_circle(self):
        self.move(2.0, 2.0, 5.0)

    def draw_polygon(self, sides):
        angle = 2 * math.pi / sides
        for _ in range(sides):
            self.move(2.0, 0.0, 1.0)
            self.move(0.0, angle, 1.0)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleShape()

    time.sleep(2)

    node.get_logger().info("Drawing Square")
    node.draw_square()

    time.sleep(2)

    node.get_logger().info("Drawing Circle")
    node.draw_circle()

    time.sleep(2)

    node.get_logger().info("Drawing Pentagon")
    node.draw_polygon(5)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

