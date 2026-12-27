import os
import requests
import logging
import json

logger = logging.getLogger("WorkforceAIGhost.gemini")

API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-flash-latest:generateContent"
API_KEY = os.getenv("GEMINI_API_KEY")


def send_to_gemini(prompt: str, temperature: float = 0.7, max_tokens: int = 800):
    if not API_KEY:
        return {"success": False, "error": "GEMINI_API_KEY not configured"}

    headers = {"Content-Type": "application/json"}

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            params={"key": API_KEY},
            timeout=30
        )

        logger.info(f"Gemini Status: {response.status_code}")
        logger.info(f"Gemini Raw Response: {response.text[:300]}")

        if response.status_code != 200:
            return {
                "success": False,
                "error": f"Gemini API error: {response.status_code} | {response.text}"
            }

        data = response.json()

        try:
            generated_text = data["candidates"][0]["content"]["parts"][0]["text"]
        except:
            generated_text = ""

        return {"success": True, "response": generated_text}

    except Exception as e:
        logger.error(f"Gemini Exception: {str(e)}", exc_info=True)
        return {"success": False, "error": str(e)}
