"""5 topics x 3 levels x 140 seeds = 2,100 generator and checker cases."""
import pytest
from sympy import Symbol, solve, sympify
from tutor.checker import check
from tutor.questions import LEVELS, TOPICS, generate


@pytest.mark.parametrize("seed", range(140))
@pytest.mark.parametrize("level", list(LEVELS))
@pytest.mark.parametrize("topic", TOPICS)
def test_question_is_solvable(topic, level, seed):
    q = generate(topic, level, seed)
    assert solve(sympify(q.equation), Symbol("x")) == [q.answer]
    assert check(f"x = {q.answer}", q.answer) == "correct"
    assert check(str(q.answer + 1), q.answer) == "incorrect"
