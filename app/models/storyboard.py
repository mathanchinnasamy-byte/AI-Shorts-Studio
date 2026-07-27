import json

from app.services.groq_service import GroqService
from app.core.prompts import STORYBOARD_PROMPT


class StoryboardAgent:

    def __init__(self):
        self.groq = GroqService()

    def generate(self, script):

        prompt = f"""
Convert this narration into storyboard scenes.

Narration:

{script}
"""

        response = self.groq.generate(
            STORYBOARD_PROMPT,
            prompt,
            temperature=0.2
        )

        response = response.replace("```json", "")
        response = response.replace("```", "")
        response = response.strip()

        return json.loads(response)