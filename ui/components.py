import streamlit as st


def header():

    st.title("🎬 AI Shorts Studio")

    st.caption(
        "Generate professional AI Shorts with a single click."
    )


def sidebar():

    st.sidebar.title("Settings")

    style = st.sidebar.selectbox(
        "Video Style",
        [
            "Cinematic",
            "Documentary",
            "Anime",
            "Modern"
        ]
    )

    voice = st.sidebar.selectbox(
        "Voice",
        [
            "Female",
            "Male"
        ]
    )

    duration = st.sidebar.selectbox(
        "Duration",
        [
            "30 Seconds",
            "60 Seconds"
        ]
    )

    return style, voice, duration