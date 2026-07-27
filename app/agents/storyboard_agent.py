import json
import re

from app.core.prompts import STORYBOARD_PROMPT
from app.services.groq_service import GroqService


class StoryboardAgent:
    """
    Converts a narration script into a structured storyboard.
    """

    def __init__(self):
        self.groq = GroqService()

    def generate(self, script: str) -> dict:

        if not script or not script.strip():
            raise ValueError("Script cannot be empty.")

        response = self.groq.chat(
            system_prompt=STORYBOARD_PROMPT,
            user_prompt=script,
        )

        print("\n========== RAW STORYBOARD ==========")
        print(response)
        print("====================================\n")

        cleaned = self._extract_json(response)

        try:
            storyboard = json.loads(cleaned)

        except json.JSONDecodeError as e:
            raise ValueError(
                f"Failed to parse storyboard JSON.\n\n{e}\n\nResponse:\n{cleaned}"
            )

        if "scenes" not in storyboard:
            raise ValueError(
                "Storyboard JSON must contain a 'scenes' field."
            )

        if not isinstance(storyboard["scenes"], list):
            raise ValueError(
                "'scenes' must be a list."
            )

        return storyboard

    def _extract_json(self, text: str) -> str:
        """
        Extracts the first JSON object from a model response.
        """

        text = text.strip()

        text = re.sub(
            r"^```(?:json)?",
            "",
            text,
            flags=re.IGNORECASE,
        ).strip()

        text = re.sub(
            r"```$",
            "",
            text,
        ).strip()

        start = text.find("{")
        end = text.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(
                "No JSON object found in the AI response."
            )

        return text[start:end + 1]