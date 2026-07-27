from moviepy import vfx


class EffectsService:
    """
    Provides cinematic effects for image clips.
    """

    def __init__(self):
        self.zoom_strength = 0.12
        self.fade_duration = 0.5

    def ken_burns(self, clip):
        """
        Smooth cinematic zoom-in.
        """

        duration = max(clip.duration, 0.1)

        return clip.with_effects([
            vfx.Resize(
                lambda t: 1 + (self.zoom_strength * (t / duration))
            )
        ])

    def fade(self, clip):
        """
        Smooth fade-in and fade-out.
        """

        return clip.with_effects([
            vfx.FadeIn(self.fade_duration),
            vfx.FadeOut(self.fade_duration)
        ])