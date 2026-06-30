import os
import sys
from pathlib import Path
from typing import Callable, Dict, Optional

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from evaluation.metrics import evaluate
from interpolation.generate_flow import generate_flow
from interpolation.interpolate import generate_frames as interpolated_frames

ProgressCallback = Optional[Callable[[str, int], None]]


def run_pipeline(day1_path: str, day5_path: str, progress_callback: ProgressCallback = None) -> Dict:
    """Run the full interpolation pipeline and return outputs."""
    def _progress(message: str, value: int) -> None:
        if progress_callback:
            progress_callback(message, value)

    _progress("Loading RAFT model", 10)
    flow_outputs = generate_flow(day1_path, day5_path)

    _progress("Computing optical flow", 30)
    frames = interpolated_frames(day1_path, flow_outputs["flow"])

    _progress("Warping Day2", 55)
    _progress("Warping Day3", 70)
    _progress("Warping Day4", 85)

    _progress("Evaluating generated frames", 90)
    metrics = evaluate(day5_path, frames["day4"])

    _progress("Evaluation complete", 100)

    return {
        "frames": frames,
        "flow": flow_outputs,
        "metrics": metrics
    }
