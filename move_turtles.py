import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class TurtleController(Node):
    def __init__(self, turtle_name='turtle1'):
        super().__init__('turtle_controller_' + turtle_name)
        self.publisher = self.create_publisher(Twist, f'/{turtle_name}/cmd_vel', 10)

    def move_forward(self, speed=2.0, duration=2.0):
        msg = Twist()
        msg.linear.x = speed
        msg.angular.z = 0.0
        end_time = time.time() + duration
        self.get_logger().info(f'{self.get_name()} is moving forward...')
        while time.time() < end_time:
            self.publisher.publish(msg)
            time.sleep(0.1)
        self.stop()

    def rotate(self, angular_speed=1.0, duration=2.0):
        msg = Twist()
        msg.linear.x = 0.0
        msg.angular.z = angular_speed
        end_time = time.time() + duration
        self.get_logger().info(f'{self.get_name()} is rotating...')
        while time.time() < end_time:
            self.publisher.publish(msg)
            time.sleep(0.1)
        self.stop()

    def stop(self):
        msg = Twist()
        self.publisher.publish(msg)
        self.get_logger().info(f'{self.get_name()} stopped.')

def move_in_square(turtle: TurtleController, side_length=2.0, speed=2.0):
    """Moves the turtle in a square path."""
    for _ in range(4):
        turtle.move_forward(speed, side_length)
        turtle.rotate(1.57, 1.0)  # ~90 degrees

def move_in_circle(turtle: TurtleController, speed=1.0, angular_speed=1.0, duration=6.0):
    """Moves the turtle in a circular path."""
    msg = Twist()
    msg.linear.x = speed
    msg.angular.z = angular_speed
    end_time = time.time() + duration
    turtle.get_logger().info(f'{turtle.get_name()} is moving in a circle...')
    while time.time() < end_time:
        turtle.publisher.publish(msg)
        time.sleep(0.1)
    turtle.stop()

def main():
    rclpy.init()

    # ------------------------------------------
    # Basic manual-like movement (forward + rotate)
    # Uncomment the block below to try basic movement instead of shapes.
    """
    turtle1 = TurtleController('turtle1')
    turtle1.move_forward(2.0, 2.0)
    turtle1.rotate(1.0, 2.0)

    turtle2 = TurtleController('turtle2')
    turtle2.move_forward(1.5, 2.0)
    turtle2.rotate(-1.0, 2.0)
    turtle1.destroy_node()
    turtle2.destroy_node()
    rclpy.shutdown()
    return
    """
    # ------------------------------------------

    # Turtle1 moves in a square
    turtle1 = TurtleController('turtle1')
    move_in_square(turtle1)

    # Turtle2 moves in a circle
    turtle2 = TurtleController('turtle2')
    move_in_circle(turtle2)

    turtle1.destroy_node()
    turtle2.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
