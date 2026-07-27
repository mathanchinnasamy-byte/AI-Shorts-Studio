from app.services.tts_service import TTSService


class VoiceAgent:
    """
    Generates narration audio from the script.
    """

    def __init__(self):
        self.tts = TTSService()

    def generate(self, script: str) -> str:

        if not script or not script.strip():
            raise ValueError("Script cannot be empty.")

        return self.tts.generate(script)