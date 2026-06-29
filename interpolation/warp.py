import os
import cv2
import numpy as np

# -----------------------
# Paths
# -----------------------
IMAGE_PATH = "data/raw/day1.png"
FLOW_PATH = "data/outputs/flow.npy"
OUTPUT_PATH = "data/outputs/day3.png"

# -----------------------
# Load Image
# -----------------------
image = cv2.imread(IMAGE_PATH)

if image is None:
    raise FileNotFoundError(f"Image not found: {IMAGE_PATH}")

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Resize to match RAFT input
image = cv2.resize(image, (512, 512))

# -----------------------
# Load Optical Flow
# -----------------------
flow = np.load(FLOW_PATH)

print("Flow shape:", flow.shape)

# -----------------------
# Create Coordinate Grid
# -----------------------
h, w = flow.shape[:2]

grid_x, grid_y = np.meshgrid(
    np.arange(w),
    np.arange(h)
)

grid_x = grid_x.astype(np.float32)
grid_y = grid_y.astype(np.float32)

# -----------------------
# Warp halfway (Day3)
# -----------------------
t = 0.5

map_x = grid_x + flow[:, :, 0] * t
map_y = grid_y + flow[:, :, 1] * t

warped = cv2.remap(
    image,
    map_x,
    map_y,
    interpolation=cv2.INTER_LINEAR,
    borderMode=cv2.BORDER_REFLECT
)

# -----------------------
# Save Output
# -----------------------
os.makedirs("data/outputs", exist_ok=True)

warped_bgr = cv2.cvtColor(warped, cv2.COLOR_RGB2BGR)
cv2.imwrite(OUTPUT_PATH, warped_bgr)

print(f"Saved: {OUTPUT_PATH}")
print("Done!")