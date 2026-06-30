import streamlit as st


def render_loading_animation() -> None:
    st.markdown(
        """
        <div class='glass-card loader-card'>
            <div class='loader-shell'>
                <div class='loader-orbit'></div>
                <div class='loader-core'></div>
                <div class='loader-glow'></div>
            </div>
            <p style='margin-top:1rem; color:#cbd5e1;'>Mission Control is initializing the AI pipeline...</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
