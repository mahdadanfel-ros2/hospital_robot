import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import math

class WalkController(Node):
    def __init__(self):
        super().__init__('walk_controller')
        
        # Publishers pour chaque joint
        self.left_hip_pub  = self.create_publisher(Float64, '/left_hip_pos', 10)
        self.right_hip_pub = self.create_publisher(Float64, '/right_hip_pos', 10)
        self.left_knee_pub  = self.create_publisher(Float64, '/left_knee_pos', 10)
        self.right_knee_pub = self.create_publisher(Float64, '/right_knee_pos', 10)
        
        self.timer = self.create_timer(0.05, self.walk_cycle)  # 20Hz
        self.t = 0.0
        self.get_logger().info('Walk controller démarré !')

    def walk_cycle(self):
        self.t += 0.05
        amplitude = 0.4  # radians

        # Mouvement sinusoïdal alterné gauche/droite
        left_hip  = Float64()
        right_hip = Float64()
        left_knee  = Float64()
        right_knee = Float64()

        left_hip.data  =  amplitude * math.sin(self.t)
        right_hip.data = -amplitude * math.sin(self.t)
        left_knee.data  = amplitude * 0.5 * abs(math.sin(self.t))
        right_knee.data = amplitude * 0.5 * abs(math.sin(self.t + math.pi))

        self.left_hip_pub.publish(left_hip)
        self.right_hip_pub.publish(right_hip)
        self.left_knee_pub.publish(left_knee)
        self.right_knee_pub.publish(right_knee)

def main(args=None):
    rclpy.init(args=args)
    node = WalkController()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()

