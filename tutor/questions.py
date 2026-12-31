"""Procedural question generator: every answer is known exactly, with no LLM involved."""
import random
from dataclasses import dataclass

TOPICS = ["One-step equations", "Two-step equations", "Variables on both sides",
          "Brackets", "Word problems"]
LEVELS = {"Beginner": 10, "Intermediate": 25, "Advanced": 60}


@dataclass(frozen=True)
class Question:
    topic: str
    text: str
    equation: str  # SymPy syntax, used to verify the answer independently
    answer: int
    hint: str


def _term(n: int) -> str:
    return f"+ {n}" if n >= 0 else f"- {-n}"


def generate(topic: str, level: str, seed: int | None = None) -> Question:
    rng = random.Random(seed)
    k = LEVELS[level]
    x = rng.randint(1 if level == "Beginner" else -k, k)
    a, b = rng.randint(2, 9), rng.randint(1, k)

    if topic == "One-step equations":
        return Question(topic, f"Solve: x + {b} = {x + b}", f"x + {b} - ({x + b})", x,
                        "Do the opposite operation on both sides.")
    if topic == "Two-step equations":
        c = a * x + b
        return Question(topic, f"Solve: {a}x + {b} = {c}", f"{a}*x + {b} - ({c})", x,
                        "Remove the constant first, then divide.")
    if topic == "Variables on both sides":
        c = rng.randint(1, a - 1)
        d = (a - c) * x + b
        return Question(topic, f"Solve: {a}x + {b} = {c}x {_term(d)}",
                        f"{a}*x + {b} - ({c}*x + {d})", x, "Collect the x terms on one side.")
    if topic == "Brackets":
        c = a * (x + b)
        return Question(topic, f"Solve: {a}(x + {b}) = {c}", f"{a}*(x + {b}) - ({c})", x,
                        "Divide by the outside number, or expand the bracket.")
    if topic == "Word problems":
        x = abs(x) or 1
        c = a * x + b
        return Question(topic, f"Ravi buys {a} identical pens and a ₹{b} notebook. "
                        f"He pays ₹{c}. What is the price of one pen in rupees?",
                        f"{a}*x + {b} - ({c})", x, "Let x be the price of one pen.")
    raise ValueError(f"Unknown topic: {topic}")
