import os
import sys
import cv2
import torch
import numpy as np
from argparse import Namespace
from PIL import Image

# -----------------------
# RAFT Setup
# -----------------------
RAFT_PATH = os.path.abspath("models/RAFT")
sys.path.append(os.path.join(RAFT_PATH, "core"))

from raft import RAFT
from utils.utils import InputPadder
from utils import flow_viz

DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

print(f"Using device: {DEVICE}")

# -----------------------
# Load RAFT Model
# -----------------------
args = Namespace(
    small=False,
    mixed_precision=False,
    alternate_corr=False
)

model = RAFT(args)

checkpoint = torch.load(
    "models/weights/raft-sintel.pth",
    map_location=torch.device(DEVICE)
)

# Remove "module." prefix if present
if "module." in list(checkpoint.keys())[0]:
    checkpoint = {
        k.replace("module.", ""): v
        for k, v in checkpoint.items()
    }

model.load_state_dict(checkpoint)
model.to(DEVICE)
model.eval()

print("RAFT Loaded")

# -----------------------
# Load Images
# -----------------------
def load_image(path):
    img = Image.open(path).convert("RGB")

    # Ensure same size
    img = img.resize((512, 512))

    img = np.array(img).astype(np.uint8)

    img = torch.from_numpy(img).permute(2, 0, 1).float()

    return img[None].to(DEVICE)

image1 = load_image("data/raw/day1.png")
image2 = load_image("data/raw/day5.png")

print("Images Loaded")
print("Image1 Shape:", image1.shape)
print("Image2 Shape:", image2.shape)

# -----------------------
# Pad Images
# -----------------------
padder = InputPadder(image1.shape)
image1, image2 = padder.pad(image1, image2)

# -----------------------
# Generate Optical Flow
# -----------------------
with torch.no_grad():
    flow_low, flow_up = model(
        image1,
        image2,
        iters=20,
        test_mode=True
    )

print("Optical Flow Generated")

# -----------------------
# Convert Flow to Image
# -----------------------
flow_up = padder.unpad(flow_up[0]).permute(1, 2, 0).cpu().numpy()

flow_img = flow_viz.flow_to_image(flow_up)

# -----------------------
# Save Output
# -----------------------
os.makedirs("data/outputs", exist_ok=True)

# Save raw optical flow so it can be reused later for warping
np.save("data/outputs/flow.npy", flow_up)

flow_npy_path = "data/outputs/flow.npy"
visualization_path = "data/outputs/flow_visualization.png"

cv2.imwrite(
    visualization_path,
    flow_img[:, :, ::-1]
)

print(f"Saved: {flow_npy_path}")
print(f"Saved: {visualization_path}")
print("Done!")