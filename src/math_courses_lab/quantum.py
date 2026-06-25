"""Manipulations matricielles de mécanique quantique sans dépendance lourde."""

import numpy as np
from numpy.typing import NDArray

ComplexArray = NDArray[np.complex128]

KET_ZERO: ComplexArray = np.array([1, 0], dtype=complex)
KET_ONE: ComplexArray = np.array([0, 1], dtype=complex)
PAULI_X: ComplexArray = np.array([[0, 1], [1, 0]], dtype=complex)
PAULI_Y: ComplexArray = np.array([[0, -1j], [1j, 0]], dtype=complex)
PAULI_Z: ComplexArray = np.array([[1, 0], [0, -1]], dtype=complex)
HADAMARD: ComplexArray = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)


def normalize(state: ComplexArray) -> ComplexArray:
    norm = np.linalg.norm(state)
    if np.isclose(norm, 0):
        raise ValueError("Un état nul ne peut pas être normalisé.")
    return np.asarray(state / norm, dtype=complex)


def measurement_probabilities(state: ComplexArray) -> NDArray[np.float64]:
    normalized = normalize(state)
    return np.asarray(np.abs(normalized) ** 2, dtype=float)


def expectation(state: ComplexArray, operator: ComplexArray) -> complex:
    normalized = normalize(state)
    return complex(normalized.conj().T @ operator @ normalized)


def density_matrix(state: ComplexArray) -> ComplexArray:
    normalized = normalize(state)
    return np.outer(normalized, normalized.conj())


def bell_state() -> ComplexArray:
    return normalize(np.kron(KET_ZERO, KET_ZERO) + np.kron(KET_ONE, KET_ONE))
