import requests
import time
from config import OPENROUTER_API_KEY, OPENROUTER_MODEL

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

def call_llm(prompt: str, max_retries: int = 2, retry_delay: int = 3) -> str:
    """
    Always returns plain text response from the LLM.
    Returns empty string on failure.
    """
    if not OPENROUTER_API_KEY:
        print("OPENROUTER_API_KEY missing")
        return ""

        print("\n[STEP] Calling LLM...")
        print(f"Model: {OPENROUTER_MODEL}")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
        }

    payload = {
            "model": OPENROUTER_MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

    for attempt in range(1, max_retries + 1):
        try:
            print("\n[STEP] Calling LLM...")
            print(f"Model: {OPENROUTER_MODEL}")
            print(f"[DEBUG] LLM attempt {attempt}/{max_retries}")

            response = requests.post(
                OPENROUTER_URL,
                headers=headers,
                json=payload,
                timeout=120
            )

            data = response.json()

            if "choices" in data:
                text = data["choices"][0]["message"]["content"].strip()
                if text:
                    print("[STEP] LLM response received")
                    return text

                print("LLM returned empty text response")

            else:
                print("LLM API Response Error:")
                print(data)

                error_code = data.get("error", {}).get("code")
                if error_code not in [429, 500, 502, 503, 504]:
                    return ""

            if attempt < max_retries:
                print(f"[INFO] Retrying LLM call in {retry_delay} seconds...")
                time.sleep(retry_delay)

        except Exception as e:
            print("LLM Error:", e)

            if attempt < max_retries:
                print(f"[INFO] Retrying LLM call in {retry_delay} seconds...")
                time.sleep(retry_delay)

    return ""