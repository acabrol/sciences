"""États, mesures et opérateurs d’un qubit."""

import numpy as np

from math_courses_lab.quantum import HADAMARD, KET_ZERO, PAULI_Z, expectation
from math_courses_lab.quantum import measurement_probabilities as probabilities

state = HADAMARD @ KET_ZERO
print("État |+> :", state)
print("Probabilités :", probabilities(state))
print("<sigma_z> :", np.real_if_close(expectation(state, PAULI_Z)))
