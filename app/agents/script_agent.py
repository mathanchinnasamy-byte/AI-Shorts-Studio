from app.core.prompts import SCRIPT_PROMPT
from app.services.groq_service import GroqService


class ScriptAgent:
    """
    Generates a short-form narration script using Groq.
    """

    def __init__(self):
        self.groq = GroqService()

    def generate(self, topic: str) -> str:

        topic = topic.strip()

        if not topic:
            raise ValueError("Topic cannot be empty.")

        return self.groq.chat(
            system_prompt=SCRIPT_PROMPT,
            user_prompt=topic
        )