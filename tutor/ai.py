"""Gemini API wrapper with an offline fallback."""
import os
from pathlib import Path

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
SYSTEM = """You are a patient Class 8 algebra tutor for students aged 13-14.
Teach only algebra (variables, expressions, linear equations). Politely refuse other topics.
Use simple language, short steps and one worked example. Accept spelling mistakes.
If asked for the answer to a practice question, give a hint first.
Match the learner's level: {level}. End with one short question to the learner."""
FALLBACK = ("AI is offline. A linear equation has a variable with highest power 1. "
            "Keep it balanced: do the same operation to both sides.")


def _api_key() -> str | None:
    env = Path(__file__).resolve().parents[1] / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8-sig").splitlines():
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip("\"'")
    return os.getenv("GEMINI_API_KEY")


def ask(prompt: str, level: str) -> str:
    key = _api_key()
    if not key:
        return FALLBACK + "\n\n(Add your API key to the .env file.)"
    try:
        from google import genai
        client = genai.Client(api_key=key)
        reply = client.models.generate_content(
            model=MODEL, contents=prompt[:1000],
            config={"system_instruction": SYSTEM.format(level=level)})
        return reply.text or FALLBACK
    except Exception as error:  # keep the app usable on network or key errors
        return f"{FALLBACK}\n\n(API error: {type(error).__name__})"