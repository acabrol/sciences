"""Expériences d’algèbre linéaire."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class EigenResult:
    values: NDArray[np.complex128]
    vectors: NDArray[np.complex128]


def eigensystem(matrix: list[list[float]]) -> EigenResult:
    array = np.asarray(matrix, dtype=float)
    values, vectors = np.linalg.eig(array)
    return EigenResult(values=values, vectors=vectors)


def kernel_basis(matrix: list[list[float]], tolerance: float = 1e-10) -> NDArray[np.float64]:
    array = np.asarray(matrix, dtype=float)
    _, singular_values, vh = np.linalg.svd(array)
    rank = int(np.sum(singular_values > tolerance))
    return vh[rank:].T


def is_unitary(matrix: list[list[complex]], tolerance: float = 1e-10) -> bool:
    array = np.asarray(matrix, dtype=complex)
    identity = np.eye(array.shape[0], dtype=complex)
    return bool(np.allclose(array.conj().T @ array, identity, atol=tolerance))
