"""SQLite persistence for learner progress."""
import sqlite3
from contextlib import closing
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).with_name("progress.db")
SCHEMA = Path(__file__).with_name("schema.sql").read_text()


def _connect(path):
    conn = sqlite3.connect(path)
    conn.executescript(SCHEMA)
    return conn


def record(learner: str, topic: str, correct: bool, path=DB_PATH) -> None:
    with closing(_connect(path)) as conn, conn:
        conn.execute("INSERT INTO attempts (learner, topic, correct) VALUES (?, ?, ?)",
                     (learner, topic, int(correct)))


def summary(learner: str, path=DB_PATH) -> pd.DataFrame:
    with closing(_connect(path)) as conn:
        df = pd.read_sql_query(
            "SELECT topic, COUNT(*) AS attempted, SUM(correct) AS correct "
            "FROM attempts WHERE learner = ? GROUP BY topic", conn, params=(learner,))
    df["accuracy"] = (100 * df["correct"] / df["attempted"]).round(1)
    return df


def recommend(df: pd.DataFrame) -> str:
    if df.empty:
        return "Start with One-step equations."
    weakest = df.sort_values("accuracy").iloc[0]
    if weakest["accuracy"] < 70:
        return f"Practise {weakest['topic']} again."
    return "Well done. Try a new topic or a harder level."
