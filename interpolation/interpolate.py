import os
import cv2
import numpy as np


INPUT_IMAGE = "data/raw/day1.png"
FLOW_FILE = "data/outputs/flow.npy"
OUTPUT_DIR = "data/outputs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def warp(image, flow, t):
    """
    Warp image using a scaled optical flow.

    Parameters
    ----------
    image : ndarray
        Input image.
    flow : ndarray
        Optical flow from Day1 -> Day5.
    t : float
        Interpolation factor.
    """

    h, w = flow.shape[:2]

    # Scale the flow
    scaled_flow = flow * t

    # Coordinate grid
    x, y = np.meshgrid(np.arange(w), np.arange(h))

    map_x = (x + scaled_flow[:, :, 0]).astype(np.float32)
    map_y = (y + scaled_flow[:, :, 1]).astype(np.float32)

    warped = cv2.remap(
        image,
        map_x,
        map_y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_REFLECT
    )

    return warped


def main():

    image = cv2.imread(INPUT_IMAGE)

    if image is None:
        raise FileNotFoundError(INPUT_IMAGE)

    flow = np.load(FLOW_FILE)

    frames = {
        "day2.png": 0.25,
        "day3.png": 0.50,
        "day4.png": 0.75
    }

    for filename, t in frames.items():

        result = warp(image, flow, t)

        path = os.path.join(OUTPUT_DIR, filename)

        cv2.imwrite(path, result)

        print(f"Saved {path}")


if __name__ == "__main__":
    main()