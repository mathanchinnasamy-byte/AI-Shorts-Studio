from pathlib import Path

from moviepy import (
    AudioFileClip,
    ImageClip,
    CompositeAudioClip,
    concatenate_videoclips,
)

from app.services.effects_service import EffectsService
from app.services.music_service import MusicService
from app.services.subtitle_service import SubtitleService


class VideoService:
    """
    Creates the final AI Shorts video.
    """

    def __init__(self):
        self.effects = EffectsService()
        self.music = MusicService()
        self.subtitle = SubtitleService()

    def create_video(
        self,
        images,
        audio_path,
        output_path,
        script=""
    ):

        print("\n========== VIDEO ==========")

        if not images:
            raise ValueError("No images were provided.")

        audio_path = Path(audio_path)

        if not audio_path.exists():
            raise FileNotFoundError(
                f"Audio file not found:\n{audio_path}"
            )

        output_path = Path(output_path)
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # -----------------------------
        # Load narration
        # -----------------------------
        narration = AudioFileClip(str(audio_path))
        print(f"Narration duration : {narration.duration:.2f} sec")

        narration = narration.with_volume_scaled(2.0)

        # -----------------------------
        # Background music
        # -----------------------------
        background_music = self.music.load_music(
            narration.duration
        )

        if background_music:
            final_audio = CompositeAudioClip([
                background_music,
                narration
            ])
        else:
            final_audio = narration

        # -----------------------------
        # Scene duration
        # -----------------------------
        scene_duration = narration.duration / len(images)

        clips = []

        for image in images:

            image_path = Path(image)

            if not image_path.exists():
                raise FileNotFoundError(
                    f"Image not found:\n{image_path}"
                )

            clip = (
                ImageClip(str(image_path))
                .with_duration(scene_duration)
                .resized(height=1920)
            )

            clip = self.effects.ken_burns(clip)
            clip = self.effects.fade(clip)

            clips.append(clip)

        # -----------------------------
        # Combine clips
        # -----------------------------
        video = concatenate_videoclips(
            clips,
            method="compose"
        )

        video = video.resized(width=1080)
        video = video.with_audio(final_audio)

        # -----------------------------
        # Subtitles
        # -----------------------------
        if script.strip():
            video = self.subtitle.add_subtitles(
                video,
                script
            )

        print(f"Video duration : {video.duration:.2f} sec")

        # -----------------------------
        # Export
        # -----------------------------
        video.write_videofile(
            str(output_path),
            fps=30,
            codec="libx264",
            audio_codec="aac",
            preset="medium",
            threads=4,
            logger="bar"
        )

        print(f"Video saved : {output_path}")
        print("===========================\n")

        # -----------------------------
        # Cleanup
        # -----------------------------
        for obj in [video, narration, background_music]:
            try:
                if obj is not None and hasattr(obj, "close"):
                    obj.close()
            except Exception:
                pass

        try:
            if (
                final_audio is not narration
                and hasattr(final_audio, "close")
            ):
                final_audio.close()
        except Exception:
            pass

        return str(output_path)