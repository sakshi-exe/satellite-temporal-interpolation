import base64
from pathlib import Path
from typing import Dict

import streamlit as st
import streamlit.components.v1 as st_components


def render_sidebar_menu() -> None:
    sidebar = """
    <div class='sidebar-panel'>
        <div class='sidebar-title'>MISSION CONTROL</div>
        <div class='sidebar-menu'>
            <div class='sidebar-item'>🏠 <span>Dashboard</span></div>
            <div class='sidebar-item'>🛰 <span>Upload Images</span></div>
            <div class='sidebar-item'>⚙ <span>Generate Frames</span></div>
            <div class='sidebar-item'>📈 <span>Evaluation</span></div>
            <div class='sidebar-item'>🖼 <span>Visual Comparison</span></div>
            <div class='sidebar-item'>⬇ <span>Download Results</span></div>
            <div class='sidebar-item'>ℹ <span>About Project</span></div>
        </div>
        <div class='sidebar-footer'>
            <span>Satellite Temporal Interpolation</span>
            <small>Premium mission dashboard</small>
        </div>
    </div>
    """
    st.sidebar.markdown(sidebar, unsafe_allow_html=True)


def render_hero_section() -> None:
    hero = """
    <div class='hero-panel'>
        <div class='hero-copy'>
            <div class='eyebadge'>Mission Ready</div>
            <h1>Satellite Temporal Interpolation</h1>
            <p>Fill in the Frames Seamlessly using AI-powered Optical Flow.</p>
            <div class='hero-actions'>
                <button class='hero-button'>Launch Mission</button>
            </div>
            <div class='hero-notes'>
                <span>Deep space analytics</span>
                <span>Glassmorphism interface</span>
                <span>Real-time frame generation</span>
            </div>
        </div>
        <div class='hero-visual'>
            <div class='planet-orbit'></div>
            <div class='planet-sphere'></div>
            <div class='satellite-shell'>
                <div class='satellite-body'></div>
                <div class='satellite-panel left'></div>
                <div class='satellite-panel right'></div>
            </div>
        </div>
    </div>
    """
    st.markdown(hero, unsafe_allow_html=True)


def render_upload_section(title: str, description: str, key: str):
    st.markdown(f"<div class='glass-card upload-card'><h4>{title}</h4><p>{description}</p></div>", unsafe_allow_html=True)
    uploaded = st.file_uploader("", type=["png", "jpg", "jpeg"], key=key)
    if uploaded:
        st.image(uploaded, use_column_width=True, caption=f"{title} Preview")
    return uploaded


def render_progress_timeline(progress_value: int) -> str:
    steps = [
        "Loading RAFT",
        "Computing Optical Flow",
        "Generating Day2",
        "Generating Day3",
        "Generating Day4",
        "Computing Metrics",
    ]
    threshold = int(progress_value / 100 * (len(steps) - 1))
    items = []
    for index, step in enumerate(steps):
        status_class = "active" if index <= threshold else "pending"
        items.append(f"<div class='timeline-step {status_class}'><span></span><strong>{step}</strong></div>")
    return f"<div class='timeline-panel'>{''.join(items)}</div>"


def render_results_section(frames: Dict[str, str], flow_vis: str) -> None:
    st.markdown("<h2 class='section-title'>Generated Mission Frames</h2>", unsafe_allow_html=True)
    cols = st.columns(3, gap="large")
    frame_keys = ["day2", "day3", "day4"]
    labels = ["Day 2", "Day 3", "Day 4"]
    for col, key, label in zip(cols, frame_keys, labels):
        with col:
            st.markdown(f"<div class='glass-card result-card'><h4>{label}</h4></div>", unsafe_allow_html=True)
            path = frames.get(key, "")
            if path and Path(path).exists():
                st.image(str(path), use_column_width=True)
            else:
                st.info("Pending generation")


def _encode_image(path: str) -> str:
    if not path or not Path(path).exists():
        return ""
    data = Path(path).read_bytes()
    suffix = Path(path).suffix.lstrip(".")
    encoded = base64.b64encode(data).decode("utf-8")
    return f"data:image/{suffix};base64,{encoded}"


def render_comparison_slider(day1_path: str, day3_path: str, day5_path: str) -> None:
    st.markdown("<h2 class='section-title'>Visual Comparison</h2>", unsafe_allow_html=True)
    if not Path(day1_path).exists() or not Path(day3_path).exists() or not Path(day5_path).exists():
        st.warning("Upload the images and generate frames to unlock the comparison view.")
        return

    left_data = _encode_image(day1_path)
    right_data = _encode_image(day3_path)
    if left_data and right_data:
        html = f"""
        <div class='compare-card'>
            <div class='compare-copy'>
                <h3>Input Day 1 vs Generated Day 3</h3>
            </div>
            <div class='compare-frame'>
                <img src='{left_data}' class='compare-img base-image' />
                <div class='compare-overlay' id='overlay'>
                    <img src='{right_data}' class='compare-img overlay-image' />
                </div>
                <input type='range' min='0' max='100' value='50' id='compare-slider' class='compare-slider' />
            </div>
        </div>
        <script>
            const overlay = document.getElementById('overlay');
            const slider = document.getElementById('compare-slider');
            slider.oninput = function() {{ overlay.style.width = this.value + '%'; }};
        </script>
        """
        st_components.html(html, height=420, scrolling=False)

    left_data = _encode_image(day5_path)
    right_data = _encode_image(day3_path)
    if left_data and right_data:
        html = f"""
        <div class='compare-card'>
            <div class='compare-copy'>
                <h3>Input Day 5 vs Generated Day 3</h3>
            </div>
            <div class='compare-frame'>
                <img src='{left_data}' class='compare-img base-image' />
                <div class='compare-overlay' id='overlay2'>
                    <img src='{right_data}' class='compare-img overlay-image' />
                </div>
                <input type='range' min='0' max='100' value='50' id='compare-slider-2' class='compare-slider' />
            </div>
        </div>
        <script>
            const overlay2 = document.getElementById('overlay2');
            const slider2 = document.getElementById('compare-slider-2');
            slider2.oninput = function() {{ overlay2.style.width = this.value + '%'; }};
        </script>
        """
        st_components.html(html, height=420, scrolling=False)


def render_optical_flow_panel(flow_vis: str) -> None:
    st.markdown("<h2 class='section-title'>Optical Flow Visualization</h2>", unsafe_allow_html=True)
    if flow_vis and Path(flow_vis).exists():
        st.markdown("<div class='glass-card flow-card'><h4>Optical Flow Map</h4></div>", unsafe_allow_html=True)
        st.image(str(flow_vis), use_column_width=True)
    else:
        st.info("Optical flow visualization will appear here after generation.")


def render_metrics_cards(metrics: Dict[str, float]) -> None:
    st.markdown("<h2 class='section-title'>Performance Metrics</h2>", unsafe_allow_html=True)
    items = [
        ("SSIM", metrics.get("ssim", 0.0), "Accuracy of generated frames", "#60a5fa"),
        ("PSNR", metrics.get("psnr", 0.0), "Noise and fidelity score", "#38bdf8"),
        ("RMSE", metrics.get("rmse", 0.0), "Pixel-level error", "#a78bfa"),
    ]
    cols = st.columns(3, gap="large")
    for col, (title, value, subtitle, accent) in zip(cols, items):
        with col:
            st.markdown(
                f"<div class='glass-card metric-card'><div class='metric-icon' style='background:{accent}33; border-color:{accent};'>{title[0]}</div><div><h3>{title}</h3><h1>{value:.4f}</h1><p>{subtitle}</p></div></div>",
                unsafe_allow_html=True,
            )


def render_download_center(download_paths: Dict[str, str]) -> None:
    st.markdown("<h2 class='section-title'>Download Center</h2>", unsafe_allow_html=True)
    cols = st.columns(4, gap="large")
    for col, (label, path) in zip(cols, download_paths.items()):
        with col:
            st.markdown(f"<div class='glass-card download-card'><h4>{label}</h4><p>Secure mission asset ready for export.</p></div>", unsafe_allow_html=True)
            if path and Path(path).exists():
                st.download_button(label, data=Path(path).read_bytes(), file_name=Path(path).name, mime="image/png")
            else:
                st.button(label, disabled=True)


def render_about_section() -> None:
    about = """
    <div class='about-panel'>
        <div><h2>Project Architecture</h2><p>A premium mission flow for satellite interpolation using optical flow.</p></div>
        <div class='architecture-grid'>
            <div class='arch-step'>Input Images</div>
            <div class='arch-arrow'>→</div>
            <div class='arch-step'>RAFT Optical Flow</div>
            <div class='arch-arrow'>→</div>
            <div class='arch-step'>Motion Estimation</div>
            <div class='arch-arrow'>→</div>
            <div class='arch-step'>Warping</div>
            <div class='arch-arrow'>→</div>
            <div class='arch-step'>Interpolation</div>
            <div class='arch-arrow'>→</div>
            <div class='arch-step'>Evaluation</div>
        </div>
    </div>
    """
    st.markdown(about, unsafe_allow_html=True)
