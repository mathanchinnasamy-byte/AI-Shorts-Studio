from pydantic import BaseModel


class StoryScene(BaseModel):
    scene: int
    duration: int
    narration: str
    visual_prompt: str


class Storyboard(BaseModel):
    scenes: list[StoryScene]