from app.services.video_service import VideoService


class VideoAgent:

    def __init__(self):
        self.video = VideoService()

    def generate(
        self,
        images,
        audio,
        script
    ):

        return self.video.create_video(
            images=images,
            audio_path=audio,
            output_path="output/videos/ai_short.mp4",
            script=script,
        )