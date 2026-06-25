import numpy as np
import pytest

from math_courses_lab.probability import expectation, simulate_coin


def test_expectation() -> None:
    assert expectation([0, 1], [0.25, 0.75]) == pytest.approx(0.75)


def test_coin_frequency_converges_reasonably() -> None:
    result = simulate_coin(10_000)
    assert result.running_frequency[-1] == pytest.approx(0.5, abs=0.03)


def test_coin_values_are_binary() -> None:
    result = simulate_coin(20)
    assert set(np.unique(result.flips)) <= {0, 1}
