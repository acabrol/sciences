"""Galerie de figures couvrant plusieurs notions des parcours."""

import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt
import numpy as np

from math_courses_lab.plotting import (
    save_derivative_plot,
    save_function_plot,
    save_integral_plot,
)
from math_courses_lab.probability import simulate_coin
from math_courses_lab.quantum import measurement_probabilities


def _save_coin_plot(output: Path) -> Path:
    simulation = simulate_coin(2_000)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(simulation.running_frequency)
    axis.axhline(0.5, color="black", linestyle="--", label="Probabilité théorique")
    axis.set(
        title="Convergence de la fréquence des piles",
        xlabel="Nombre de lancers",
        ylabel="Fréquence",
    )
    axis.legend()
    axis.grid(alpha=0.25)
    figure.tight_layout()
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output


def _save_wave_plot(output: Path) -> Path:
    x = np.linspace(0, 4 * np.pi, 800)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(x, np.sin(x), label=r"$\sin(x)$")
    axis.plot(x, np.sin(x + np.pi / 2), label=r"$\sin(x+\pi/2)$")
    axis.set(title="Ondes et déphasage", xlabel="x", ylabel="amplitude")
    axis.legend()
    axis.grid(alpha=0.25)
    figure.tight_layout()
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output


def _save_quantum_plot(output: Path) -> Path:
    theta = np.linspace(0, np.pi / 2, 500)
    probabilities = np.array(
        [measurement_probabilities(np.array([np.cos(value), np.sin(value)])) for value in theta]
    )
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(theta, probabilities[:, 0], label=r"$P(0)$")
    axis.plot(theta, probabilities[:, 1], label=r"$P(1)$")
    axis.set(title="Probabilités de mesure d’un qubit", xlabel=r"$\theta$", ylabel="probabilité")
    axis.legend()
    axis.grid(alpha=0.25)
    figure.tight_layout()
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output


def generate_gallery(output_directory: Path) -> list[Path]:
    output_directory.mkdir(parents=True, exist_ok=True)
    files = [
        save_derivative_plot(output_directory / "derivee_et_tangente.png"),
        save_integral_plot(output_directory / "integrale_aire.png"),
        save_function_plot(
            lambda x: x**2,
            (-3, 3),
            output_directory / "fonction_carre.png",
            title="Fonction carré",
        ),
        _save_coin_plot(output_directory / "probabilites_lancers.png"),
        _save_wave_plot(output_directory / "ondes_dephasage.png"),
        _save_quantum_plot(output_directory / "qubit_probabilites.png"),
    ]
    return files
