import os
import sys
import torch
from argparse import Namespace

RAFT_PATH = os.path.abspath("models/RAFT")
sys.path.append(os.path.join(RAFT_PATH, "core"))

from raft import RAFT

DEVICE = "mps" if torch.backends.mps.is_available() else "cpu"

print(f"Using device: {DEVICE}")

args = Namespace(
    small=False,
    mixed_precision=False,
    alternate_corr=False
)

model = RAFT(args)

weights_path = "models/weights/raft-sintel.pth"

checkpoint = torch.load(
    weights_path,
    map_location=torch.device(DEVICE)
)

# Handle DataParallel checkpoints
if "module." in list(checkpoint.keys())[0]:
    checkpoint = {k.replace("module.", ""): v for k, v in checkpoint.items()}

model.load_state_dict(checkpoint)

model.to(DEVICE)
model.eval()

print("RAFT Loaded Successfully")
