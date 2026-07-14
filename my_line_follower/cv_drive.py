import rclpy # Python Client Library for ROS 2
from sensor_msgs.msg import Image # Image is the message type
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge # Package to convert between ROS and OpenCV Images
import cv2 # OpenCV library
import numpy as np

bridge = CvBridge()
pub = None # Global publisher so the callback can access it directly

def callback(data):
    global pub
    
    # 1. Read the image and convert it to OpenCV format
    frame = bridge.imgmsg_to_cv2(data, desired_encoding='bgr8')
    
    # 2. Make the image grayscale and apply thresholding
    gray_image = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray_image, 127, 255, cv2.THRESH_BINARY)
    
    # 3. TAKE PIXELS FIRST (Before drawing over them!)
    # Numpy matrix tracking is [row, col] -> [y, x]
    pixle1 = thresh[470, 280]
    pixle2 = thresh[470, 360]
    print(pixle1, pixle2)
    
    # 4. DRAW AFTER TRACKING THE PIXELS
    # Drawing a circles to visually see where your targets are
    cv2.circle(frame, center=(280, 470), radius=5, color=(255, 0, 0), 
    thickness=-1)
    cv2.circle(frame, center=(360, 470), radius=5, color=(255, 0, 0), 
    thickness=-1)

    cv2.imshow('Thresh Image', frame)
    cv2.waitKey(1)
    
    # 5. MOVEMENT LOGIC (Must live here inside the callback to run every frame)
    msg = Twist()
    msg.linear.x = 0
    msg.angular.z = 0
    if pixle1 == 0 and pixle2 == 0:
        msg.linear.x += 0.5
        msg.angular.z = 0.0
        print('f') # Forward
    elif pixle1 == 0 and pixle2 != 0:
        msg.linear.x = 0.0
        msg.angular.z =+ 0.5
        print('l') # Left
    elif pixle2 == 0 and pixle1 != 0:
        msg.linear.x = 0.0
        msg.angular.z += -0.5
        print('r') # Right
    else:
        msg.linear.x = 0.0
        msg.angular.z = 0.0
        
    # Publish the velocity command if the publisher is ready
    
    pub.publish(msg)


def main():
    global pub
    rclpy.init()
    node = rclpy.create_node('camera_viewer')
    
    # Initialize the global publisher
    pub = node.create_publisher(Twist, '/cmd_vel', 10)
    
    # Create the subscription pointing straight to the callback
    node.create_subscription(Image, '/camera/image_raw', callback, 10)

    print("Line follower running...")
    rclpy.spin(node)
    
    # Cleanup
    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()