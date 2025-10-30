import rclpy
from rclpy.node import Node 
from geometry_msgs.msg import PointStamped

class BluePub(Node) :
    def __init__(self):
        super().__init__("blue_topic")
        self.publisher = self.create_publisher(PointStamped,'blue_topic',10)
        self.timer = self.create_timer(1.0,self.pubpoint)
        self.get_logger().info("Publishing Point ")

    def pubpoint(self) :
        msg = PointStamped()
        msg.header.frame_id = "map"
        msg.header.stamp = self.get_clock().now().to_msg()

        msg.point.x = 5.0
        msg.point.y = 3.0
        msg.point.z = 0.5

        self.publisher.publish(msg)
        self.get_logger().info(f"Publish Point : ({msg.point.x},{msg.point.y},{msg.point.z})")

def main(args=None) :
    rclpy.init(args=args)
    node = BluePub()
    rclpy.spin(node)
    node.destroy_node()     
    rclpy.shutdown()

if __name__ == "__main__" :
    main()