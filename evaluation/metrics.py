import cv2
import numpy as np
from math import sqrt
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr


def _calculate_rmse(img1: np.ndarray, img2: np.ndarray) -> float:
    """Return RMSE between two grayscale image arrays."""
    return sqrt(np.mean((img1.astype(np.float32) - img2.astype(np.float32)) ** 2))


def evaluate(reference_path: str, generated_path: str) -> dict:
    """Evaluate generated imagery against a reference image."""
    ref = cv2.imread(reference_path)
    gen = cv2.imread(generated_path)

    if ref is None:
        raise FileNotFoundError(reference_path)
    if gen is None:
        raise FileNotFoundError(generated_path)

    ref = cv2.resize(ref, (512, 512))
    gen = cv2.resize(gen, (512, 512))

    ref_gray = cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY)
    gen_gray = cv2.cvtColor(gen, cv2.COLOR_BGR2GRAY)

    return {
        "ssim": float(ssim(ref_gray, gen_gray)),
        "psnr": float(psnr(ref_gray, gen_gray)),
        "rmse": float(_calculate_rmse(ref_gray, gen_gray))
    }


if __name__ == "__main__":
    metrics = evaluate("data/raw/day5.png", "data/outputs/day4.png")
    print(metrics)
