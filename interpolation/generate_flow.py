import os
import sys
from pathlib import Path

import cv2
import numpy as np
import torch
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from interpolation.optical_flow import load_raft_model
from utils.utils import InputPadder
from utils import flow_viz

OUTPUT_DIR = ROOT_DIR / "data" / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def _load_image_tensor(image_path: str) -> torch.Tensor:
    image = Image.open(image_path).convert("RGB")
    image = image.resize((512, 512))
    array = np.array(image).astype(np.uint8)
    tensor = torch.from_numpy(array).permute(2, 0, 1).float()
    return tensor[None]


def generate_flow(day1_path: str, day5_path: str) -> dict:
    """Generate raw optical flow and save visualization outputs."""
    model = load_raft_model()
    device = next(model.parameters()).device

    image1 = _load_image_tensor(day1_path).to(device)
    image2 = _load_image_tensor(day5_path).to(device)

    padder = InputPadder(image1.shape)
    image1, image2 = padder.pad(image1, image2)

    with torch.no_grad():
        _, flow_up = model(
            image1,
            image2,
            iters=20,
            test_mode=True
        )

    flow_tensor = padder.unpad(flow_up[0]).permute(1, 2, 0).cpu().numpy()

    flow_path = OUTPUT_DIR / "flow.npy"
    visualization_path = OUTPUT_DIR / "flow_visualization.png"

    np.save(str(flow_path), flow_tensor)
    flow_img = flow_viz.flow_to_image(flow_tensor)
    cv2.imwrite(str(visualization_path), flow_img[:, :, ::-1])

    return {
        "flow": str(flow_path),
        "visualization": str(visualization_path)
    }


if __name__ == "__main__":
    result = generate_flow("data/raw/day1.png", "data/raw/day5.png")
    print(result)
