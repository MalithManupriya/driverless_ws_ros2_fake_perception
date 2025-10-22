import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, Point
import numpy as np

class PurePursuit(Node):
    def __init__(self):
        super().__init__('pure_pursuit')
        self.subscription = self.create_subscription(Point, '/midline', self.midline_cb, 10)
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.lookahead = 1.0
        self.path = []
        self.timer = self.create_timer(0.1, self.control)
        self.get_logger().info("Pure Pursuit Controller active")

    def midline_cb(self, msg):
        self.path.append([msg.x, msg.y])

    def control(self):
        if len(self.path) < 2:
            return
        target = np.array(self.path[-1])
        cmd = Twist()
        cmd.linear.x = 1.0
        cmd.angular.z = np.clip(2 * (target[1]) / (self.lookahead**2), -1.0, 1.0)
        self.publisher.publish(cmd)
        self.get_logger().info(f"Command: v={cmd.linear.x:.2f}, ω={cmd.angular.z:.2f}")

def main(args=None):
    rclpy.init(args=args)
    node = PurePursuit()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
