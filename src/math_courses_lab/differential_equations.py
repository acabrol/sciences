"""Résolution numérique d’équations différentielles ordinaires."""

from collections.abc import Callable

import numpy as np
from numpy.typing import NDArray
from scipy.integrate import solve_ivp


def solve_scalar_ode(
    derivative: Callable[[float, NDArray[np.float64]], NDArray[np.float64]],
    interval: tuple[float, float],
    initial_value: float,
    points: int = 500,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    times = np.linspace(interval[0], interval[1], points)
    solution = solve_ivp(
        derivative,
        interval,
        np.array([initial_value], dtype=float),
        t_eval=times,
        rtol=1e-9,
        atol=1e-11,
    )
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.t, solution.y[0]


def harmonic_oscillator(
    omega: float, interval: tuple[float, float], position: float, velocity: float
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    def system(_time: float, state: NDArray[np.float64]) -> NDArray[np.float64]:
        return np.array([state[1], -(omega**2) * state[0]])

    times = np.linspace(interval[0], interval[1], 800)
    solution = solve_ivp(system, interval, [position, velocity], t_eval=times)
    if not solution.success:
        raise RuntimeError(solution.message)
    return solution.t, solution.y[0], solution.y[1]
