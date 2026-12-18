from pathlib import Path
import requests
from urllib.parse import quote
from config import API_KEY
OUTPUT_FILE = Path(__file__).resolve().parent / "psy_image.png"
def generate_image(
    prompt: str,
    width: int = 1024,
    height: int = 1024,
) -> str | None:
    if not prompt:
        return None

    headers = {
        "Authorization": f"Bearer {API_KEY}",
    }
    params = {
        "width": width,
        "height": height,
        "model": "flux",
    }
    encoded_prompt = quote(prompt, safe="")
    url = f"https://gen.pollinations.ai/image/{encoded_prompt}"

    try:
        response = requests.get(url, params=params, headers=headers, timeout=60)
        print("Pollinations status:", response.status_code)
        if response.status_code != 200:
            print("Pollinations error body:", response.text[:500])
            return None

        OUTPUT_FILE.write_bytes(response.content)
        return str(OUTPUT_FILE)
    except requests.RequestException as e:
        print("Ошибка запроса к Pollinations:", e)
        return None


if __name__ == "__main__":
    test_prompt = (
        "A beautiful 5-panel visual mind map and mood board collage, flat vector illustration style. "
        "No text, no letters, no words, no numbers, no typography. "
        "Center has an empty glowing circle. "
        "Around it 5 vibrant illustrated panels connected by lines: "
        "1) blue panel with stormy clouds and rain (anxiety), "
        "2) yellow panel with warm sunbeams and cozy house (safe place), "
        "3) purple panel with starry night and winding road (future), "
        "4) green panel with blooming flower and mountain peak (goal), "
        "5) pink panel with soft waves and heart (mood). "
        "Clean UI dashboard layout, pastel colors, soft shadows, modern minimalistic vector art."
)
    print(generate_image(test_prompt))