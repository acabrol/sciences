"""Création de figures PNG directement intégrables aux cours Markdown."""

from collections.abc import Callable
import os
from pathlib import Path

os.environ.setdefault("MPLBACKEND", "Agg")
import matplotlib.pyplot as plt
import numpy as np


def save_function_plot(
    function: Callable[[np.ndarray], np.ndarray],
    domain: tuple[float, float],
    output: Path,
    *,
    title: str,
    xlabel: str = "x",
    ylabel: str = "f(x)",
) -> Path:
    output.parent.mkdir(parents=True, exist_ok=True)
    x = np.linspace(domain[0], domain[1], 800)
    y = function(x)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(x, y, linewidth=2)
    axis.axhline(0, color="black", linewidth=0.7)
    axis.axvline(0, color="black", linewidth=0.7)
    axis.grid(alpha=0.25)
    axis.set(title=title, xlabel=xlabel, ylabel=ylabel)
    figure.tight_layout()
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output


def save_derivative_plot(output: Path) -> Path:
    x = np.linspace(-3, 3, 800)
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(x, x**2, label=r"$f(x)=x^2$", linewidth=2)
    axis.plot(x, 2 * x, label=r"$f'(x)=2x$", linewidth=2)
    x0 = 1.5
    tangent = x0**2 + 2 * x0 * (x - x0)
    axis.plot(x, tangent, "--", label="Tangente en x=1,5")
    axis.grid(alpha=0.25)
    axis.legend()
    axis.set(title="Fonction, dérivée et tangente", xlabel="x")
    figure.tight_layout()
    output.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output


def save_integral_plot(output: Path) -> Path:
    x = np.linspace(0, 2, 600)
    y = x**2
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.plot(x, y, linewidth=2, label=r"$f(x)=x^2$")
    axis.fill_between(x, 0, y, alpha=0.3, label=r"$\int_0^2 x^2\,dx$")
    axis.grid(alpha=0.25)
    axis.legend()
    axis.set(title="L’intégrale comme aire algébrique", xlabel="x", ylabel="f(x)")
    figure.tight_layout()
    output.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output, dpi=180)
    plt.close(figure)
    return output
