import json
from pathlib import Path

import streamlit as st

from app.pipeline import generate_short
from ui.components import header, sidebar


# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="AI Shorts Studio",
    page_icon="🎬",
    layout="wide",
)

# ----------------------------------------------------
# Custom CSS
# ----------------------------------------------------

css_file = Path("ui/styles.css")

if css_file.exists():
    st.markdown(
        f"<style>{css_file.read_text()}</style>",
        unsafe_allow_html=True,
    )

# ----------------------------------------------------
# Header
# ----------------------------------------------------

header()

style, voice, duration = sidebar()

# ----------------------------------------------------
# Layout
# ----------------------------------------------------

left, right = st.columns([3, 2])

# ====================================================
# LEFT PANEL
# ====================================================

with left:

    st.title("🎬 AI Shorts Studio")

    topic = st.text_input(
        "Topic",
        placeholder="Example: The Dark Truth About Samurai",
    )

    generate = st.button(
        "🚀 Generate AI Short",
        use_container_width=True,
    )

    if generate:

        if not topic.strip():
            st.warning("Please enter a topic.")
            st.stop()

        progress = st.progress(0)

        status = st.empty()

        try:

            status.info("Generating script...")
            progress.progress(10)

            result = generate_short(topic)

            progress.progress(100)
            status.success("Generation complete!")

            st.success("🎉 AI Short created successfully!")

            # ----------------------------------------
            # Script
            # ----------------------------------------

            st.subheader("Generated Script")

            st.text_area(
                "",
                value=result["script"],
                height=220,
            )

            # ----------------------------------------
            # Storyboard
            # ----------------------------------------

            with st.expander("Storyboard JSON"):

                st.json(result["storyboard"])

            # ----------------------------------------
            # Images
            # ----------------------------------------

            st.subheader("Generated Images")

            cols = st.columns(2)

            for i, image in enumerate(result["images"]):

                if Path(image).exists():

                    with cols[i % 2]:

                        st.image(
                            image,
                            use_container_width=True,
                        )

            # ----------------------------------------
            # Video
            # ----------------------------------------

            video_path = result["video"]

            if Path(video_path).exists():

                st.subheader("Final Video")

                st.video(video_path)

                with open(video_path, "rb") as file:

                    st.download_button(
                        "⬇ Download Video",
                        data=file,
                        file_name="ai_short.mp4",
                        mime="video/mp4",
                        use_container_width=True,
                    )

            else:

                st.error("Video was not created.")

        except Exception as e:

            st.exception(e)

# ====================================================
# RIGHT PANEL
# ====================================================

with right:

    st.subheader("Project Status")

    st.metric("Resolution", "1080 × 1920")
    st.metric("FPS", "30")
    st.metric("AI Model", "Llama 3.3 70B")

    st.divider()

    st.subheader("Pipeline")

    st.success("✔ Research")
    st.success("✔ Script Generation")
    st.success("✔ Storyboard")
    st.success("✔ Image Generation")
    st.success("✔ Narration")
    st.success("✔ Background Music")
    st.success("✔ Subtitles")
    st.success("✔ Video Rendering")

    st.divider()

    st.info(
        "Powered by Groq + Tavily + Edge TTS + Pollinations AI + MoviePy"
    )