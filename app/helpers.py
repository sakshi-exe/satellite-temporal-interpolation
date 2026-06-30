import os
from pathlib import Path
from typing import Dict, Tuple

import streamlit as st


def save_uploaded_file(uploaded_file, target_path: Path) -> str:
    """Save an uploaded file to disk."""
    target_path.parent.mkdir(parents=True, exist_ok=True)
    with open(target_path, "wb") as buffer:
        buffer.write(uploaded_file.getbuffer())
    return str(target_path)


def validate_image_upload(uploaded_file) -> Tuple[bool, str]:
    """Validate the uploaded image file type."""
    if uploaded_file is None:
        return False, "No file uploaded."

    allowed = ["png", "jpg", "jpeg"]
    extension = uploaded_file.name.split(".")[-1].lower()
    if extension not in allowed:
        return False, f"Unsupported file type: {extension}."

    return True, ""


def build_download_paths(frame_paths: Dict[str, str], flow_path: str) -> Dict[str, str]:
    """Build download labels and paths for the output assets."""
    return {
        "Download Day2": frame_paths.get("day2", ""),
        "Download Day3": frame_paths.get("day3", ""),
        "Download Day4": frame_paths.get("day4", ""),
        "Download Flow": flow_path,
    }
