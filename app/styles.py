import streamlit as st


def inject_global_styles() -> None:
    style = """
    <style>
    :root {
        color-scheme: dark;
        font-family: 'Inter', sans-serif;
        font-feature-settings: 'ss01' on;
    }

    body,
    .stApp {
        background: radial-gradient(circle at top, rgba(56,189,248,0.12), transparent 22%), radial-gradient(circle at bottom right, rgba(168,85,247,0.12), transparent 20%), linear-gradient(180deg, #020613 0%, #050c22 48%, #02040d 100%);
        color: #f8fafc;
        overflow-x: hidden;
    }

    .starfield,
    .starfield-2,
    .starfield-3 {
        position: fixed;
        inset: 0;
        z-index: -1;
        pointer-events: none;
    }

    .starfield {
        background-image: radial-gradient(circle, rgba(255,255,255,0.65) 1px, transparent 1px);
        background-size: 140px 140px;
        opacity: 0.3;
        animation: drift 80s linear infinite;
    }

    .starfield-2 {
        background-image: radial-gradient(circle, rgba(143,212,255,0.45) 1px, transparent 1px);
        background-size: 110px 110px;
        opacity: 0.2;
        animation: drift 120s linear reverse infinite;
    }

    .starfield-3 {
        background-image: radial-gradient(circle, rgba(168,85,247,0.35) 1px, transparent 1px);
        background-size: 180px 180px;
        opacity: 0.16;
        animation: drift 100s linear infinite;
    }

    @keyframes drift {
        from { background-position: 0 0; }
        to { background-position: 1600px 1600px; }
    }

    .hero-panel,
    .glass-card,
    .metric-card,
    .download-card,
    .result-card,
    .flow-card,
    .compare-card,
    .about-panel {
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 28px;
        box-shadow: 0 28px 70px rgba(0, 0, 0, 0.24);
        backdrop-filter: blur(18px);
        transition: transform 0.25s ease, box-shadow 0.25s ease;
    }

    .hero-panel:hover,
    .glass-card:hover,
    .metric-card:hover,
    .download-card:hover,
    .result-card:hover,
    .flow-card:hover,
    .compare-card:hover,
    .about-panel:hover {
        transform: translateY(-4px);
        box-shadow: 0 32px 82px rgba(0, 0, 0, 0.28);
    }

    .hero-panel {
        display: grid;
        grid-template-columns: 1.2fr 0.8fr;
        gap: 2rem;
        padding: 3rem;
        margin-bottom: 2rem;
        overflow: hidden;
    }

    .hero-copy {
        max-width: 680px;
    }

    .eyebadge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.8rem 1rem;
        border-radius: 999px;
        background: rgba(56,189,248,0.18);
        color: #bef264;
        font-size: 0.92rem;
        text-transform: uppercase;
        letter-spacing: 0.16em;
        margin-bottom: 1.5rem;
        border: 1px solid rgba(56,189,248,0.32);
    }

    .hero-panel h1 {
        font-size: clamp(2.8rem, 4.8vw, 5.2rem);
        line-height: 1.02;
        margin-bottom: 1rem;
        color: #f8fafc;
    }

    .hero-panel p {
        color: #cbd5e1;
        font-size: 1.05rem;
        max-width: 620px;
        margin-bottom: 1.8rem;
    }

    .hero-actions {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        align-items: center;
    }

    .hero-button {
        border: none;
        padding: 1rem 2rem;
        border-radius: 999px;
        color: #020617;
        font-weight: 700;
        background: linear-gradient(135deg, #3b82f6 0%, #0ea5e9 100%);
        cursor: pointer;
        box-shadow: 0 18px 36px rgba(59,130,246,0.28);
    }

    .hero-notes {
        display: flex;
        gap: 1rem;
        flex-wrap: wrap;
        color: #94a3b8;
        margin-top: 1.8rem;
    }

    .hero-notes span {
        background: rgba(255,255,255,0.05);
        padding: 0.8rem 1rem;
        border-radius: 999px;
        border: 1px solid rgba(255,255,255,0.12);
    }

    .hero-visual {
        position: relative;
        min-height: 420px;
    }

    .planet-orbit {
        position: absolute;
        inset: 0;
        border: 1px solid rgba(56,189,248,0.18);
        border-radius: 50%;
        filter: blur(1px);
    }

    .planet-sphere {
        position: absolute;
        top: 50%;
        left: 50%;
        width: 320px;
        height: 320px;
        transform: translate(-50%, -50%);
        border-radius: 50%;
        background: radial-gradient(circle at 30% 30%, #8dd1ff 0%, #12335c 35%, #020617 100%);
        box-shadow: inset 0 0 40px rgba(103,212,255,0.25), 0 0 80px rgba(56,189,248,0.2);
        animation: float 8s ease-in-out infinite alternate;
    }

    .satellite-shell {
        position: absolute;
        top: 20%;
        right: 10%;
        width: 160px;
        height: 120px;
        transform: rotate(18deg);
        animation: float 9s ease-in-out infinite alternate-reverse;
    }

    .satellite-body {
        position: absolute;
        inset: 24px 34px;
        border-radius: 18px;
        background: linear-gradient(135deg, rgba(255,255,255,0.12), rgba(56,189,248,0.22));
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 22px 60px rgba(0,0,0,0.22);
    }

    .satellite-panel {
        position: absolute;
        width: 36px;
        height: 100px;
        background: linear-gradient(180deg, rgba(56,189,248,0.3), rgba(59,130,246,0.15));
        border-radius: 16px;
        border: 1px solid rgba(255,255,255,0.12);
    }

    .satellite-panel.left { left: 0; top: 10px; }
    .satellite-panel.right { right: 0; top: 10px; }

    .section-spacer {
        height: 24px;
    }

    .section-divider {
        margin: 2rem 0;
        border-top: 1px solid rgba(148,163,184,0.16);
    }

    .section-title {
        font-size: 2rem;
        margin-bottom: 1rem;
        color: #eff6ff;
    }

    .glass-card {
        padding: 1.8rem;
    }

    .upload-card {
        margin-bottom: 1rem;
    }

    .timeline-panel {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .timeline-step {
        padding: 1rem 1rem 0.9rem;
        border-radius: 20px;
        border: 1px solid rgba(255,255,255,0.1);
        background: rgba(255,255,255,0.04);
        color: #cbd5e1;
        min-height: 85px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    .timeline-step.active {
        border-color: rgba(56,189,248,0.35);
        background: rgba(56,189,248,0.1);
        color: #eff6ff;
    }

    .timeline-step span {
        width: 12px;
        height: 12px;
        border-radius: 50%;
        display: inline-block;
        background: rgba(56,189,248,0.6);
        box-shadow: 0 0 18px rgba(56,189,248,0.25);
    }

    .compare-card {
        padding: 1.4rem;
        margin-bottom: 1.8rem;
    }

    .compare-frame {
        position: relative;
        overflow: hidden;
        border-radius: 24px;
        border: 1px solid rgba(255,255,255,0.12);
        background: rgba(2,6,16,0.75);
    }

    .compare-img {
        width: 100%;
        height: auto;
        display: block;
    }

    .compare-overlay {
        position: absolute;
        top: 0;
        left: 0;
        height: 100%;
        width: 50%;
        overflow: hidden;
        border-right: 1px solid rgba(255,255,255,0.15);
    }

    .compare-slider {
        width: 100%;
        margin-top: 1rem;
        accent-color: #38bdf8;
    }

    .metric-card {
        display: grid;
        grid-template-columns: 72px auto;
        gap: 1rem;
        align-items: center;
    }

    .metric-icon {
        width: 72px;
        height: 72px;
        border-radius: 20px;
        display: grid;
        place-items: center;
        font-size: 1.5rem;
        color: #f8fafc;
        border: 1px solid;
    }

    .metric-card h1 {
        font-size: 2.4rem;
        margin: 0;
    }

    .metric-card h3 {
        margin: 0 0 0.5rem;
        color: #cbd5e1;
    }

    .download-card {
        padding: 1.4rem;
    }

    .download-card p {
        color: #94a3b8;
        margin: 0.6rem 0 0;
    }

    .about-panel {
        padding: 2rem;
    }

    .architecture-grid {
        display: grid;
        grid-template-columns: repeat(9, minmax(0, 1fr));
        gap: 0.75rem;
        margin-top: 1.5rem;
        align-items: center;
    }

    .arch-step {
        grid-column: span 1;
        min-height: 80px;
        border-radius: 20px;
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1rem;
        background: rgba(255,255,255,0.04);
        color: #eff6ff;
        border: 1px solid rgba(56,189,248,0.16);
        text-align: center;
    }

    .arch-arrow {
        color: #60a5fa;
        text-align: center;
        font-size: 1.8rem;
    }

    .sidebar-panel {
        padding: 1.6rem;
        margin-bottom: 2rem;
        border-radius: 28px;
    }

    .sidebar-title {
        font-size: 1.1rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: #38bdf8;
        margin-bottom: 1.4rem;
    }

    .sidebar-menu {
        display: grid;
        gap: 0.9rem;
    }

    .sidebar-item {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        padding: 0.95rem 1rem;
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.08);
        background: rgba(255,255,255,0.04);
        color: #e2e8f0;
    }

    .sidebar-item span {
        color: #cbd5e1;
    }

    .sidebar-footer {
        margin-top: 2rem;
        color: #94a3b8;
        font-size: 0.95rem;
        line-height: 1.6;
    }

    .status-label {
        color: #dbeafe;
        font-size: 1rem;
        margin-bottom: 1rem;
    }

    .status-label.completed {
        color: #86efac;
    }

    input[type=range] {
        -webkit-appearance: none;
        width: 100%;
        height: 9px;
        border-radius: 999px;
        background: rgba(255,255,255,0.12);
        outline: none;
    }

    input[type=range]::-webkit-slider-thumb {
        -webkit-appearance: none;
        width: 22px;
        height: 22px;
        border-radius: 50%;
        background: #38bdf8;
        box-shadow: 0 0 22px rgba(56,189,248,0.28);
        cursor: pointer;
    }

    @keyframes float {
        0% { transform: translateY(0) translateX(0); }
        100% { transform: translateY(-18px) translateX(18px); }
    }

    @media (max-width: 1024px) {
        .hero-panel { grid-template-columns: 1fr; }
        .timeline-panel { grid-template-columns: 1fr; }
        .architecture-grid { grid-template-columns: 1fr; }
    }
    </style>
    <div class="starfield"></div>
    <div class="starfield-2"></div>
    <div class="starfield-3"></div>
    """
    st.markdown(style, unsafe_allow_html=True)
