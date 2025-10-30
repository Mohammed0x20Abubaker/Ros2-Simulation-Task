#!/usr/bin/env python3
from launch import LaunchDescription
from launch_ros.actions import Node 

def generate_launch_description():
    return LaunchDescription([
        Node(
            package="Point_publisher",
            executable="publisher",
            name="published_point",
            output="screen"
        ),
        Node(
            package="Point_publisher",
            executable="bluepub",
            name="Bluepoint",
            output="screen"

        ),
        Node(
            package="rviz2",
            executable="rviz2",
            name="rviz2",
            output="screen"
        )
    ])