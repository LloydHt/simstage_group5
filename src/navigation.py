#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import numpy as np

class FivesClass:
    def __init__(self):
        
        rospy.init_node('navigation_node', anonymous=True)
        
        
        self.cmd_vel_pub = rospy.Publisher("/cmd_vel", Twist, queue_size=10)
        
        
        self.laser_sub = rospy.Subscriber("/base_scan", LaserScan, self.callback)
        
        
        self.is_turning_around = False
        self.turn_start_time = None
        self.turn_duration = 3.0  
        
        self.rate = rospy.Rate(10)
        rospy.spin()

    def callback(self, scan_data):
        
        ranges = np.array(scan_data.ranges)
        ranges = ranges[(~np.isnan(ranges)) & (ranges > 0.0)]

        msg = Twist()

        threshold = 1.0  
        similarity_threshold = 0.2  
        front_angle = 30  
        total_samples = len(scan_data.ranges)
        mid_index = total_samples // 2
        sector_width = int((front_angle / 260.0) * total_samples)

        
        left_ranges = scan_data.ranges[mid_index:mid_index + sector_width]
        right_ranges = scan_data.ranges[mid_index - sector_width:mid_index]
        front_ranges = scan_data.ranges[mid_index - sector_width:mid_index + sector_width]

        
        valid_left_ranges = [r for r in left_ranges if not np.isnan(r) and r > 0.0]
        valid_right_ranges = [r for r in right_ranges if not np.isnan(r) and r > 0.0]
        valid_front_ranges = [r for r in front_ranges if not np.isnan(r) and r > 0.0]

        
        left_distance = np.mean(valid_left_ranges) if valid_left_ranges else float('inf')
        right_distance = np.mean(valid_right_ranges) if valid_right_ranges else float('inf')
        front_distance = np.mean(valid_front_ranges) if valid_front_ranges else float('inf')

        
        if valid_front_ranges and min(valid_front_ranges) < threshold:
            # Obstacle détecté devant
            if self.is_turning_around:
                # Continuer le demi-tour si déjà en cours
                if rospy.get_time() - self.turn_start_time < self.turn_duration:
                    msg.linear.x = 0.0
                    msg.angular.z = 1.0  # Tourner à gauche pour un demi-tour
                else:
                    # Fin du demi-tour, réinitialiser
                    self.is_turning_around = False
                    self.turn_start_time = None
                    msg.linear.x = 0.0
                    msg.angular.z = 0.0
            else:
                # Vérifier si les distances à gauche et à droite sont similaires
                if abs(left_distance - right_distance) < similarity_threshold or \
                   (not valid_left_ranges and not valid_right_ranges):
                    # Distances similaires ou pas de données valides, faire un demi-tour
                    self.is_turning_around = True
                    self.turn_start_time = rospy.get_time()
                    msg.linear.x = 0.0
                    msg.angular.z = 1.0  # Tourner à gauche pour un demi-tour
                else:
                    # Choisir le côté avec le plus d'espace
                    if left_distance > right_distance:
                        # Plus d'espace à gauche, tourner à gauche
                        msg.linear.x = 0.1
                        msg.angular.z = 0.8
                    else:
                        # Plus d'espace à droite, tourner à droite
                        msg.linear.x = 0.1
                        msg.angular.z = -0.8
        else:
            
            self.is_turning_around = False
            self.turn_start_time = None
            msg.linear.x = 1.5
            msg.angular.z = 0.0

        # Publication du message
        self.cmd_vel_pub.publish(msg)

if __name__ == '__main__':
    try:
        fives = FivesClass()  
    except rospy.ROSInterruptException:
        pass