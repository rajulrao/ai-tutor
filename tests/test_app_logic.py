import pytest
from database import db
from tutor import ai
from tutor.checker import check


@pytest.mark.parametrize("text,expected", [
    ("6", "correct"), (" x = 6 ", "correct"), ("12/2", "correct"), ("6.0", "correct"),
    ("5", "incorrect"), ("-6", "incorrect"), ("", "invalid"), ("six", "invalid"),
    ("6/0", "invalid"), ("__import__('os')", "invalid"), ("9**9**9", "invalid")])
def test_check(text, expected):
    assert check(text, 6) == expected


def test_progress_and_recommendation(tmp_path):
    path = tmp_path / "t.db"
    assert "Start" in db.recommend(db.summary("a", path))
    db.record("a", "Brackets", False, path)
    db.record("a", "Brackets", True, path)
    df = db.summary("a", path)
    assert df.iloc[0]["accuracy"] == 50
    assert "Brackets" in db.recommend(df)


def test_offline_fallback(monkeypatch):
    monkeypatch.setattr(ai, "_api_key", lambda: None)
    assert "offline" in ai.ask("hello", "Beginner")
