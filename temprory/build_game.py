import json
import os
import re
from google import genai

PROMPTS_FILE = "prompts.json"
MODEL_NAME = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")

def clean_code_block(text: str) -> str:
    text = text.strip()
    match = re.search(r"```[a-zA-Z]*\n([\s\S]*?)```", text)
    if match:
        return match.group(1).strip() + "\n"
    return text + "\n"

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY secret is missing!")

    with open(PROMPTS_FILE, "r", encoding="utf-8") as f:
        tasks = json.load(f)

    next_task = next((t for t in tasks if t.get("status") == "pending"), None)
    if not next_task:
        print("No pending prompts left.")
        return

    target_file = next_task["target_file"].replace("\\", "/").lstrip("./")
    if not (
        target_file == "index.html"
        or target_file.startswith("src/")
        or target_file.startswith("assets/")
    ):
        raise ValueError(f"Blocked unsafe target_file path: {target_file}")

    existing_code = ""
    if os.path.exists(target_file):
        with open(target_file, "r", encoding="utf-8") as f:
            existing_code = f.read()

    prompt = f"""You are a Three.js game developer.
Update `{target_file}` for this instruction:
{next_task['prompt']}

Current content: