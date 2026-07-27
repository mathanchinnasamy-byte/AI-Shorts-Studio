import json
from pathlib import Path

from app.agents.script_agent import ScriptAgent
from app.agents.storyboard_agent import StoryboardAgent
from app.agents.image_agent import ImageAgent
from app.agents.voice_agent import VoiceAgent
from app.agents.video_agent import VideoAgent


def generate_short(topic):

    output = Path("output")
    output.mkdir(exist_ok=True)

    # Script
    script = ScriptAgent().generate(topic)

    # Storyboard
    storyboard = StoryboardAgent().generate(script)

    # Images
    images = ImageAgent().generate(storyboard)

    # Voice
    voice = VoiceAgent().generate(script)

    # Video
    video = VideoAgent().generate(
    images,
    voice,
    script
)

    with open(output / "script.txt", "w", encoding="utf-8") as f:
        f.write(script)

    with open(output / "storyboard.json", "w", encoding="utf-8") as f:
        json.dump(storyboard, f, indent=4)

    return {
        "script": script,
        "storyboard": storyboard,
        "images": images,
        "voice": voice,
        "video": video,
    }