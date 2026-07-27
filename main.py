import json
from pathlib import Path

from app.agents.script_agent import ScriptAgent
from app.agents.storyboard_agent import StoryboardAgent
from app.agents.image_agent import ImageAgent
from app.agents.voice_agent import VoiceAgent
from app.agents.video_agent import VideoAgent


def main():

    topic = input("Topic: ")

    print("\nGenerating Script...")
    script = ScriptAgent().generate(topic)

    print("Generating Storyboard...")
    storyboard = StoryboardAgent().generate(script)

    print("Generating Images...")
    images = ImageAgent().generate(storyboard)

    print("Generating Voice...")
    voice = VoiceAgent().generate(script)

    print("Generating Video...")
    video = VideoAgent().generate(images, voice)

    output = Path("output")
    output.mkdir(exist_ok=True)

    # Save Script
    with open(output / "script.txt", "w", encoding="utf-8") as f:
        f.write(script)

    # Save Storyboard
    with open(output / "storyboard.json", "w", encoding="utf-8") as f:
        json.dump(storyboard, f, indent=4)

    print("\n===================================")
    print("Saved Script.")
    print("Saved Storyboard.")

    print("\nGenerated Images:")
    for img in images:
        print(img)

    print("\nVoice:")
    print(voice)

    print("\nVideo:")
    print(video)

    print("\n✅ AI Shorts Generation Completed!")


if __name__ == "__main__":
    main()