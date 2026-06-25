import numpy as np
import pytest

from math_courses_lab.quantum import HADAMARD, KET_ZERO, PAULI_Z, expectation
from math_courses_lab.quantum import measurement_probabilities as probabilities


def test_hadamard_creates_equal_superposition() -> None:
    state = HADAMARD @ KET_ZERO
    assert np.allclose(probabilities(state), [0.5, 0.5])
    assert expectation(state, PAULI_Z).real == pytest.approx(0)
