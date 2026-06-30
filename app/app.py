import os
import sys
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))
from pipeline import run_pipeline
from styles import inject_global_styles
from components import (
    render_sidebar_menu,
    render_hero_section,
    render_upload_section,
    render_progress_timeline,
    render_results_section,
    render_comparison_slider,
    render_optical_flow_panel,
    render_metrics_cards,
    render_download_center,
    render_about_section,
)
from helpers import save_uploaded_file, validate_image_upload, build_download_paths
from animations import render_loading_animation

DATA_DIR = ROOT_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
OUTPUT_DIR = DATA_DIR / "outputs"
RAW_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

st.set_page_config(
    page_title="Satellite Temporal Interpolation",
    layout="wide",
    page_icon="🛰️"
)

inject_global_styles()
render_sidebar_menu()
render_hero_section()

st.markdown("<div class='section-spacer'></div>", unsafe_allow_html=True)

upload_col1, upload_col2 = st.columns([1, 1], gap="large")
with upload_col1:
    day1_file = render_upload_section(
        "Day 1 Image",
        "Drop the first satellite capture into the mission console.",
        key="day1"
    )
with upload_col2:
    day5_file = render_upload_section(
        "Day 5 Image",
        "Drop the final satellite capture for temporal interpolation.",
        key="day5"
    )

st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)

button_disabled = day1_file is None or day5_file is None
if st.button("Launch Mission", disabled=button_disabled, key="launch"):
    valid1, error1 = validate_image_upload(day1_file)
    valid5, error5 = validate_image_upload(day5_file)

    if not valid1 or not valid5:
        if not valid1:
            st.error(error1)
        if not valid5:
            st.error(error5)
    else:
        try:
            day1_path = RAW_DIR / "day1.png"
            day5_path = RAW_DIR / "day5.png"
            save_uploaded_file(day1_file, day1_path)
            save_uploaded_file(day5_file, day5_path)

            status_placeholder = st.empty()
            progress_placeholder = st.empty()
            timeline_placeholder = st.empty()

            timeline_placeholder.markdown(render_progress_timeline(0), unsafe_allow_html=True)
            render_loading_animation()

            def _update_progress(message: str, value: int) -> None:
                status_placeholder.markdown(f"<div class='status-label'>{message}</div>", unsafe_allow_html=True)
                progress_placeholder.progress(value)
                timeline_placeholder.markdown(render_progress_timeline(value), unsafe_allow_html=True)

            results = run_pipeline(
                str(day1_path),
                str(day5_path),
                progress_callback=_update_progress
            )

            progress_placeholder.progress(100)
            status_placeholder.markdown("<div class='status-label completed'>Mission complete. Displaying results...</div>", unsafe_allow_html=True)

            frames = results.get("frames", {})
            flow_vis = results.get("flow", {}).get("visualization", "")
            metrics = results.get("metrics", {})

            st.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
            render_results_section(frames, flow_vis)
            render_comparison_slider(str(day1_path), frames.get("day3", ""), str(day5_path))
            render_optical_flow_panel(flow_vis)
            render_metrics_cards({**metrics, "frames": len([p for p in frames.values() if p])})
            render_download_center(build_download_paths(frames, flow_vis))
            render_about_section()

        except Exception as err:
            st.error(f"Pipeline failed: {err}")
            status_placeholder.error("Please verify the uploaded files and model weights.")
else:
    st.info("Upload both Day 1 and Day 5 images to enable the mission generator.")
