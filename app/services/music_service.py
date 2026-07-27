from pathlib import Path

from moviepy import AudioFileClip
from moviepy.audio.fx.AudioLoop import AudioLoop


class MusicService:

    def __init__(self):
        self.music_path = Path("assets/music/cinematic.mp3")
        self.volume = 0.15

    def load_music(self, duration):

        if not self.music_path.exists():

            print("No background music found. Continuing without music.")

            return None

        music = AudioFileClip(str(self.music_path))

        if music.duration < duration:
            music = music.with_effects([
                AudioLoop(duration=duration)
            ])
        else:
            music = music.subclipped(0, duration)

        music = music.with_volume_scaled(self.volume)

        return music