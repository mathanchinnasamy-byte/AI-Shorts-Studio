from pathlib import Path
from urllib.parse import quote

import requests

from app.core.config import IMAGE_DIR


class ImageService:

    def __init__(self):
        IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    def generate_image(self, prompt: str, filename: str):

        output_path = IMAGE_DIR / filename

        # Skip if image already exists
        if output_path.exists():
            print(f"✓ Using cached image: {filename}")
            return output_path

        print(f"\nGenerating image: {filename}")

        encoded_prompt = quote(prompt)

        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}"

        print("Requesting Pollinations AI...")

        response = requests.get(
            url,
            timeout=120
        )

        print("Response received:", response.status_code)

        response.raise_for_status()

        content_type = response.headers.get("Content-Type", "")

        print("Content-Type:", content_type)

        if "image" not in content_type.lower():
            raise Exception(
                f"Pollinations returned non-image data:\n\n{response.text[:500]}"
            )

        with open(output_path, "wb") as file:
            file.write(response.content)

        print(f"✓ Saved image -> {output_path}")

        return output_path