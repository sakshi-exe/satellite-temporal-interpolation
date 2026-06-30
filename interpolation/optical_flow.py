import functools
import os
import sys
from argparse import Namespace
from typing import Optional

import torch

RAFT_PATH = os.path.abspath("models/RAFT")
sys.path.append(os.path.join(RAFT_PATH, "core"))

from raft import RAFT


def get_device() -> str:
    """Return the preferred device for RAFT inference."""
    return "mps" if torch.backends.mps.is_available() else "cpu"


@functools.lru_cache(maxsize=1)
def load_raft_model(
    weights_path: str = "models/weights/raft-sintel.pth",
    device: Optional[str] = None
) -> RAFT:
    """Load and cache the RAFT model for optical flow inference."""
    device = device or get_device()
    args = Namespace(
        small=False,
        mixed_precision=False,
        alternate_corr=False
    )

    model = RAFT(args)

    checkpoint = torch.load(
        weights_path,
        map_location=torch.device(device)
    )

    if "module." in list(checkpoint.keys())[0]:
        checkpoint = {
            k.replace("module.", ""): v
            for k, v in checkpoint.items()
        }

    model.load_state_dict(checkpoint)
    model.to(device)
    model.eval()

    return model
