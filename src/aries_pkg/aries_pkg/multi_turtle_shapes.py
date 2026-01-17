#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.srv import Spawn
import math
import time


class MultiTurtle(Node):
    def __init__(self):
        super().__init__('multi_turtle_node')

        # velocity publishers
        self.pub_t1 = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pub_t2 = self.create_publisher(Twist, '/turtle2/cmd_vel', 10)
        self.pub_t3 = self.create_publisher(Twist, '/turtle3/cmd_vel', 10)

        # spawn service client
        self.spawn_client = self.create_client(Spawn, '/spawn')
        while not self.spawn_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /spawn service...')

    def spawn_turtle(self, x, y, theta, name):
        req = Spawn.Request()
        req.x = x
        req.y = y
        req.theta = theta
        req.name = name

        future = self.spawn_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)

    def move(self, publisher, linear, angular, duration):
        msg = Twist()
        msg.linear.x = linear
        msg.angular.z = angular

        start = time.time()
        while time.time() - start < duration:
            publisher.publish(msg)
            time.sleep(0.1)

        publisher.publish(Twist())

    def draw_square(self, pub):
        for _ in range(4):
            self.move(pub, 2.0, 0.0, 1.0)
            self.move(pub, 0.0, math.pi / 2, 1.0)

    def draw_circle(self, pub):
        self.move(pub, 2.0, 2.0, 5.0)

    def draw_triangle(self, pub):
        for _ in range(3):
            self.move(pub, 2.0, 0.0, 1.0)
            self.move(pub, 0.0, 2 * math.pi / 3, 1.0)


def main(args=None):
    rclpy.init(args=args)
    node = MultiTurtle()

    # spawn extra turtles
    node.spawn_turtle(5.0, 5.0, 0.0, 'turtle2')
    node.spawn_turtle(8.0, 8.0, 0.0, 'turtle3')

    time.sleep(1)

    node.get_logger().info("Turtle1 → Square")
    node.draw_square(node.pub_t1)

    node.get_logger().info("Turtle2 → Circle")
    node.draw_circle(node.pub_t2)

    node.get_logger().info("Turtle3 → Triangle")
    node.draw_triangle(node.pub_t3)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
