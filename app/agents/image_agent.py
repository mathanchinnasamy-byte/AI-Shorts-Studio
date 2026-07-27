from app.services.image_service import ImageService


class ImageAgent:

    def __init__(self):
        self.image_service = ImageService()

    def generate(self, storyboard):

        images = []

        for scene in storyboard["scenes"]:

            filename = f"scene_{scene['scene']:02d}.png"

            image = self.image_service.generate_image(
                scene["visual_prompt"],
                filename
            )

            images.append(str(image))

        return images