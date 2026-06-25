import numpy as np

from math_courses_lab.linear_algebra import eigensystem, is_unitary, kernel_basis


def test_diagonal_eigenvalues() -> None:
    result = eigensystem([[2, 0], [0, 3]])
    assert set(np.real_if_close(result.values)) == {2, 3}


def test_kernel_basis() -> None:
    basis = kernel_basis([[1, 1]])
    assert basis.shape == (2, 1)
    assert np.allclose(np.array([[1.0, 1.0]]) @ basis, 0)


def test_hadamard_is_unitary() -> None:
    value = 1 / np.sqrt(2)
    assert is_unitary([[value, value], [value, -value]])
