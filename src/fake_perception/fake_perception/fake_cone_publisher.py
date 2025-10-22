import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
import numpy as np
import random

class FakeConePublisher(Node):
    def __init__(self):
        super().__init__('fake_cone_publisher')
        self.blue_pub = self.create_publisher(Point, '/cones/blue', 10)
        self.yellow_pub = self.create_publisher(Point, '/cones/yellow', 10)
        self.timer = self.create_timer(0.5, self.timer_callback)
        self.track_radius = 5.0
        self.angle = 0.0
        self.get_logger().info("Fake Cone Publisher started")

    def timer_callback(self):
        """Publishes simulated cone positions around a circular track"""
        self.angle += 0.1
        blue_point = Point()
        yellow_point = Point()

        # Offset cones to simulate left/right boundaries
        blue_point.x = self.track_radius * np.cos(self.angle)
        blue_point.y = self.track_radius * np.sin(self.angle)
        yellow_point.x = self.track_radius * np.cos(self.angle)
        yellow_point.y = self.track_radius * np.sin(self.angle) + 2.0

        self.blue_pub.publish(blue_point)
        self.yellow_pub.publish(yellow_point)
        self.get_logger().info(f"Published cones at angle {self.angle:.2f} rad")

def main(args=None):
    rclpy.init(args=args)
    node = FakeConePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
