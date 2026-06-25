"""Probabilités, statistiques descriptives et simulations."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray


@dataclass(frozen=True)
class CoinSimulation:
    flips: NDArray[np.int64]
    running_frequency: NDArray[np.float64]


def simulate_coin(flips: int, seed: int = 42) -> CoinSimulation:
    if flips <= 0:
        raise ValueError("Le nombre de lancers doit être strictement positif.")
    generator = np.random.default_rng(seed)
    values = generator.integers(0, 2, size=flips)
    frequency = np.cumsum(values) / np.arange(1, flips + 1)
    return CoinSimulation(flips=values, running_frequency=frequency)


def expectation(values: list[float], probabilities: list[float]) -> float:
    values_array = np.asarray(values, dtype=float)
    probabilities_array = np.asarray(probabilities, dtype=float)
    if not np.isclose(probabilities_array.sum(), 1.0):
        raise ValueError("La somme des probabilités doit valoir 1.")
    return float(values_array @ probabilities_array)
