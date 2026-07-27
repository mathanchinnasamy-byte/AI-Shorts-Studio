from moviepy import (
    TextClip,
    CompositeVideoClip,
)


class SubtitleService:

    def __init__(self):
        self.font_size = 60
        self.color = "white"
        self.stroke_color = "black"
        self.stroke_width = 3
        self.chunk_size = 4

    def add_subtitles(self, video, script):

        if not script or not script.strip():
            return video

        words = script.split()

        if len(words) == 0:
            return video

        duration_per_word = video.duration / len(words)

        subtitle_clips = []

        current_time = 0

        for i in range(0, len(words), self.chunk_size):

            text = " ".join(words[i:i + self.chunk_size])

            clip_duration = min(
                self.chunk_size,
                len(words) - i
            ) * duration_per_word

            subtitle = (
                TextClip(
                    text=text,
                    font_size=self.font_size,
                    color=self.color,
                    stroke_color=self.stroke_color,
                    stroke_width=self.stroke_width,
                    method="caption",
                    size=(900, None),
                    text_align="center",
                )
                .with_position(("center", 1600))
                .with_start(current_time)
                .with_duration(clip_duration)
            )

            subtitle_clips.append(subtitle)

            current_time += clip_duration

        return CompositeVideoClip(
            [video] + subtitle_clips,
            size=video.size
        )