import os
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

OUTPUT_DIR = ROOT_DIR / "data" / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def warp_image(image: np.ndarray, flow: np.ndarray, factor: float) -> np.ndarray:
    """Warp an image by applying a scaled optical flow field."""
    height, width = flow.shape[:2]

    x, y = np.meshgrid(np.arange(width), np.arange(height))
    map_x = (x + flow[:, :, 0] * factor).astype(np.float32)
    map_y = (y + flow[:, :, 1] * factor).astype(np.float32)

    return cv2.remap(
        image,
        map_x,
        map_y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REFLECT
    )


def generate_frames(day1_path: str, flow_path: str) -> dict:
    """Generate Day2, Day3, and Day4 from Day1 and the raw flow tensor."""
    image = cv2.imread(day1_path)
    if image is None:
        raise FileNotFoundError(f"Day1 image not found: {day1_path}")

    flow = np.load(flow_path)

    stages = {
        "day2": 0.25,
        "day3": 0.50,
        "day4": 0.75
    }

    output_paths = {}
    for label, factor in stages.items():
        warped = warp_image(image, flow, factor)
        target_path = OUTPUT_DIR / f"{label}.png"
        cv2.imwrite(str(target_path), warped)
        output_paths[label] = str(target_path)

    return output_paths


if __name__ == "__main__":
    print(generate_frames("data/raw/day1.png", "data/outputs/flow.npy"))
