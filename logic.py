import os
import requests
from urllib.parse import quote
from config import API_KEY
OUTPUT_FILE = os.path.join("psy project/psy_image.png")
def generate_image(prompt: str, width: int = 1024, height: int = 1024) -> str | None:
    if not prompt:
        return None
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }
    params = {
        "width": width,
        "height": height,
        "model": "flux",
    }
    encoded_prompt = quote(prompt, safe="")
    url = f"https://gen.pollinations.ai/image/{encoded_prompt}"
    response = requests.get(url, params=params, headers=headers, timeout=60)
    if response.status_code == 200:
        os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
        with open(OUTPUT_FILE, "wb") as f:
            f.write(response.content)
        return OUTPUT_FILE
    return None

if __name__ == "__main__":
    result = generate_image("A landscape with mountains and a river at sunrise")
    print(result)