"""Safe answer parsing and marking."""
import re
from sympy import Rational

# Whitelist: digits only, so user text never reaches an evaluator.
_PATTERN = re.compile(r"^\s*(?:x\s*=\s*)?([+-]?\d{1,9}(?:\.\d{1,9})?)(?:\s*/\s*([+-]?\d{1,9}))?\s*$", re.I)


def parse(text: str) -> Rational | None:
    match = _PATTERN.match(text or "")
    if not match:
        return None
    top, bottom = match.groups()
    if bottom is not None and int(bottom) == 0:
        return None
    return Rational(top) / Rational(bottom or "1")


def check(text: str, answer: int) -> str:
    value = parse(text)
    if value is None:
        return "invalid"
    return "correct" if value == answer else "incorrect"
