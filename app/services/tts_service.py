import asyncio
from pathlib import Path

import edge_tts


class TTSService:
    """
    Text-to-Speech service using Microsoft Edge TTS.
    """

    def __init__(self):
        self.voice = "en-US-GuyNeural"
        self.output_dir = Path("output/audio")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    async def _generate_audio(self, text: str, output_file: Path):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice,
        )

        await communicate.save(str(output_file))

    def generate(self, text: str) -> str:

        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        output_file = self.output_dir / "narration.mp3"

        try:
            asyncio.run(
                self._generate_audio(
                    text,
                    output_file
                )
            )

        except RuntimeError:
            # Handles environments where an event loop
            # is already running (e.g. Streamlit).
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)

            loop.run_until_complete(
                self._generate_audio(
                    text,
                    output_file
                )
            )

            loop.close()

        return str(output_file)