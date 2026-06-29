import cv2
import numpy as np
from skimage.metrics import structural_similarity as ssim
from skimage.metrics import peak_signal_noise_ratio as psnr
from math import sqrt


def calculate_rmse(img1, img2):
    return sqrt(np.mean((img1.astype(np.float32) - img2.astype(np.float32)) ** 2))


def calculate_metrics(reference_path, generated_path):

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

    ssim_score = ssim(ref_gray, gen_gray)
    psnr_score = psnr(ref_gray, gen_gray)
    rmse_score = calculate_rmse(ref_gray, gen_gray)

    print("=" * 40)
    print("Evaluation Metrics")
    print("=" * 40)
    print(f"SSIM : {ssim_score:.4f}")
    print(f"PSNR : {psnr_score:.2f} dB")
    print(f"RMSE : {rmse_score:.4f}")
    print("=" * 40)


if __name__ == "__main__":

    reference = "data/raw/day5.png"
    generated = "data/outputs/day4.png"

    calculate_metrics(reference, generated)