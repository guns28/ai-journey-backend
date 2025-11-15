from openai import OpenAI
from dotenv import load_dotenv
import os
import time
import json

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# A safe GPT call with retry logic
def ask_gpt(prompt: str, model="gpt-4.1", retries=3):
    for attempt in range(retries):
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.choices[0].message.content

        except Exception as e:
            print(f"Error: {e}")
            print(f"Retrying... ({attempt+1}/{retries})")
            time.sleep(1)

    return "Error: GPT failed after several attempts."


def translate_text(text, language):
    prompt = f"Translate this text to {language}:\n{text}"
    return ask_gpt(prompt)

def improve_text(text):
    prompt = f"Improve this text:\n{text}"
    return ask_gpt(prompt)

def detect_language(text):
    prompt = f"Detect the language of this text:\n{text}"
    return ask_gpt(prompt)



def ask_gpt_json(prompt: str, model="gpt-4.1", retries=3):
    """
    Ask GPT to return JSON. It will try to parse and return a Python dict.
    If parsing fails, it returns None.
    """
    json_prompt = (
        prompt
        + "\n\nRespond ONLY with valid JSON. Do not include any explanation."
    )

    raw = ask_gpt(json_prompt, model=model, retries=retries)
    try:
        return json.loads(raw)
    except Exception as e:
        print("Failed to parse JSON:", e)
        print("Raw response:", raw)
        return None