"""Golden master do Trivia.

Compara a saida completa de partidas inteiras com arquivos gravados a partir
do codigo ORIGINAL (antes da refatoracao). Qualquer mudanca de comportamento,
ate num espaco ou no erro de digitacao "corrent", faz o teste falhar.
"""
import contextlib
import io
import random
from pathlib import Path

import pytest

from trivia import play

TESTS_DIR = Path(__file__).parent
GOLDEN_DIR = TESTS_DIR / "golden"
REFERENCE_DIR = TESTS_DIR.parent.parent / "reference"


def run_game(next_roll, next_answer_is_wrong):
    """Roda uma partida e devolve tudo o que ela imprimiu."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        play(next_roll, next_answer_is_wrong)
    return buffer.getvalue()


def read_reference_sequences():
    """Le reference/randomSeq.txt: a 1a sequencia (0-9) decide se a resposta
    eh errada (valor 7) e a 2a (1-6) sao os valores do dado."""
    lines = (REFERENCE_DIR / "randomSeq.txt").read_text().splitlines()
    answers = [int(n) for n in lines[1].strip(",").split(",")]
    rolls = [int(n) for n in lines[4].strip(",").split(",")]
    return rolls, answers


def test_matches_reference_result():
    rolls, answers = read_reference_sequences()
    rolls_iter, answers_iter = iter(rolls), iter(answers)

    output = run_game(
        next_roll=lambda: next(rolls_iter),
        next_answer_is_wrong=lambda: next(answers_iter) == 7,
    )

    expected = (REFERENCE_DIR / "result.txt").read_text()
    assert output == expected


@pytest.mark.parametrize("seed", [1, 2, 3, 42, 123])
def test_matches_golden_master_for_seed(seed):
    rng = random.Random(seed)

    output = run_game(
        next_roll=lambda: rng.randrange(5) + 1,
        next_answer_is_wrong=lambda: rng.randrange(9) == 7,
    )

    expected = (GOLDEN_DIR / ("seed_%s.txt" % seed)).read_text()
    assert output == expected
