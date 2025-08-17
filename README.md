### GSD Calculator for drone images
A pair of Python scripts for calculating Ground Sampling Distance (GSD) and measuring real-world distances on images using an interactive OpenCV interface. Ideal for analyzing aerial, drone, or satellite imagery.

Table of Contents
Overview

Features

Prerequisites

Usage

1. calculate_gsd.py

2. measure_distance.py

Important Considerations


Overview 🗺️
This project provides two simple but powerful command-line tools for geospatial analysis of images.

GSD Calculation: The first script allows you to determine the Ground Sampling Distance (GSD)—the real-world size represented by a single pixel—by marking two points with a known distance between them.

Distance Measurement: The second script uses a known GSD to measure the real-world distance between any two points you select on the image.

Both scripts handle large images by displaying a scaled-down version for easy interaction, while all calculations are performed on the original image coordinates to ensure maximum precision.

Features ✨
Interactive Point Selection: Click directly on the image to select points for measurement.

GSD Calculator: Determine an image's scale (meters/pixel) from a known reference distance.

Real-World Distance Measurer: Apply a known GSD to measure unknown distances.

Large Image Support: Automatically resizes large images for display without sacrificing calculation accuracy.

Visual Feedback: Draws selected points and measured lines directly on the image preview.

Prerequisites
You'll need Python 3 and the following libraries.

OpenCV (opencv-python)

NumPy

You can install them with pip:

Bash

pip install opencv-python numpy
Usage
1. calculate_gsd.py
Use this script to find the GSD of an image when you have a feature of a known length.

Save the first script provided in the prompt as calculate_gsd.py.

Modify the script to point to your image file by changing the img_path variable.

Python

# change to your image path
img_path = "C:/path/to/your/image.jpg"
Run from the command line:

Bash

python calculate_gsd.py
An image window will open. Click two points that span a known distance (e.g., the length of a car, the width of a road).

In your terminal, you will be prompted to provide the known distance. Enter the value in meters and press Enter.

Enter real distance in meters between points: 4.5
The script will output the pixel distance and the calculated GSD, which you can use in the next script.

2. measure_distance.py
Use this script with a known GSD to measure any distance on the image.

Save the second script provided in the prompt as measure_distance.py.

Modify the script to point to your image file by changing the image_path variable.

Python

# Change to your image path
image_path = "C:/path/to/your/image.jpg"
Run from the command line:

Bash

python measure_distance.py
In your terminal, you will be prompted to enter the known GSD in meters/pixel (e.g., the value you got from the first script).

Enter GSD in meters/pixel: 0.0521
The image window will open. Click any two points you wish to measure.

The terminal will immediately output the pixel distance and the calculated real-world distance in meters.

Important Considerations ⚠️
Image Perspective: These tools assume a nadir (top-down) or orthorectified view where scale is consistent. Measurements on oblique or angled photos will be inaccurate due to perspective distortion.

Accuracy: The precision of the final measurement depends entirely on the accuracy of your mouse clicks and the correctness of the input GSD or known distance.
