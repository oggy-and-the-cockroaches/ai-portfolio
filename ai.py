from __future__ import annotations

import json
import os
import re
from typing import Any

import requests
from dotenv import load_dotenv


class genai:
    """Client wrapper for the Google Gemini generateContent REST API."""

    def __init__(self) -> None:
        load_dotenv()
        self.api = os.getenv("GEMINI_API") or os.getenv("GEMINI_API_KEY")
        self.model = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        self.end_point = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent"
        )
        self.last_error: str | None = None

    @property
    def is_configured(self) -> bool:
        return bool(self.api and self.api.strip())

    def ai(
        self,
        query: str,
        *,
        json_mode: bool = False,
        timeout: int = 45,
    ) -> str | None:
        """Send a prompt to Gemini and return the generated text, or None on error."""
        self.last_error = None
        if not self.is_configured:
            self.last_error = "GEMINI_API key not configured."
            return None

        payload: dict[str, Any] = {
            "contents": [{"parts": [{"text": query}]}],
        }
        if json_mode:
            payload["generationConfig"] = {"responseMimeType": "application/json"}

        try:
            response = requests.post(
                self.end_point,
                params={"key": self.api},
                json=payload,
                timeout=timeout,
            )
        except requests.RequestException as exc:
            self.last_error = f"Network error contacting Gemini API: {exc}"
            return None

        if response.status_code != 200:
            self.last_error = f"Gemini API error {response.status_code}: {response.text[:300]}"
            return None

        try:
            data = response.json()
            candidates = data.get("candidates") or []
            if not candidates:
                block_reason = (data.get("promptFeedback") or {}).get("blockReason")
                self.last_error = f"No candidates returned (blockReason={block_reason})."
                return None
            parts = (candidates[0].get("content") or {}).get("parts") or []
            text_parts = [p.get("text", "") for p in parts if isinstance(p, dict) and p.get("text")]
            if not text_parts:
                self.last_error = "Gemini returned an empty response."
                return None
            return "\n".join(text_parts)
        except (ValueError, KeyError, IndexError, TypeError) as exc:
            self.last_error = f"Malformed Gemini response: {exc}"
            return None


def extract_json_payload(raw_text: str) -> dict[str, Any] | None:
    """Safely extract a JSON object from an LLM response without corrupting inner backticks."""
    if not raw_text or not isinstance(raw_text, str):
        return None

    text = raw_text.strip()
    try:
        parsed = json.loads(text)
        return parsed if isinstance(parsed, dict) else None
    except json.JSONDecodeError:
        pass

    # Strip only outer markdown fences, leaving any backticks inside JSON strings intact.
    fence_match = re.match(r"^```(?:json)?\s*\n?(.*?)\n?```\s*$", text, re.DOTALL | re.IGNORECASE)
    if fence_match:
        inner = fence_match.group(1).strip()
        try:
            parsed = json.loads(inner)
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            text = inner

    # Fallback: locate the outermost JSON object boundaries.
    start = text.find("{")
    end = text.rfind("}")
    if start != -1 and end > start:
        try:
            parsed = json.loads(text[start : end + 1])
            return parsed if isinstance(parsed, dict) else None
        except json.JSONDecodeError:
            return None

    return None


if __name__ == "__main__":
    ai_instance = genai()
    user_query = input("You: ")
    if user_query:
        result = ai_instance.ai(user_query)
        if result:
            print(f"AI: {result}")
        elif ai_instance.last_error:
            print(f"Error: {ai_instance.last_error}")
