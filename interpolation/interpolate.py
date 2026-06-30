import os
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from interpolation.warp import generate_frames as warp_generate_frames


def generate_frames(day1_path: str, flow_path: str) -> dict:
    """Generate intermediate frames using the existing warp implementation."""
    return warp_generate_frames(day1_path, flow_path)


if __name__ == "__main__":
    outputs = generate_frames("data/raw/day1.png", "data/outputs/flow.npy")
    print(outputs)
