import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from visualization_msgs.msg import Marker
import numpy as np

class MidlineEstimator(Node):
    def __init__(self):
        super().__init__('midline_estimator')
        self.sub_blue = self.create_subscription(Point, '/cones/blue', self.blue_cb, 10)
        self.sub_yellow = self.create_subscription(Point, '/cones/yellow', self.yellow_cb, 10)
        self.pub_mid = self.create_publisher(Marker, '/midline', 10)
        self.blue_cones, self.yellow_cones = [], []
        self.timer = self.create_timer(0.5, self.compute_midline)
        self.get_logger().info("Midline Estimator active")

    def blue_cb(self, msg):
        self.blue_cones.append([msg.x, msg.y])

    def yellow_cb(self, msg):
        self.yellow_cones.append([msg.x, msg.y])

    def compute_midline(self):
        if not self.blue_cones or not self.yellow_cones:
            return
        b = np.array(self.blue_cones)
        y = np.array(self.yellow_cones)
        n = min(len(b), len(y))
        mid = (b[:n] + y[:n]) / 2.0

        marker = Marker()
        marker.header.frame_id = "map"
        marker.type = Marker.LINE_STRIP
        marker.action = Marker.ADD
        marker.scale.x = 0.05
        marker.color.g = 1.0
        marker.color.a = 1.0
        for x, y in mid:
            p = Point()
            p.x, p.y = float(x), float(y)
            marker.points.append(p)
        self.pub_mid.publish(marker)
        self.get_logger().info("Published midline")

def main(args=None):
    rclpy.init(args=args)
    node = MidlineEstimator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
