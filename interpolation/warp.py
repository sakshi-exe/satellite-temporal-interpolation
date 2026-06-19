import cv2
import numpy as np
import os

# Load images
img1 = cv2.imread("data/raw/day1.png")
img2 = cv2.imread("data/raw/day5.png")

# Resize to same dimensions
img1 = cv2.resize(img1, (512, 512))
img2 = cv2.resize(img2, (512, 512))

# Generate middle frame (Day3)
day3 = cv2.addWeighted(
    img1,
    0.5,
    img2,
    0.5,
    0
)

os.makedirs("data/outputs", exist_ok=True)

cv2.imwrite(
    "data/outputs/day3.png",
    day3
)

print("Saved: data/outputs/day3.png")
