"""Calculs élémentaires de relativité restreinte et générale."""

import math

SPEED_OF_LIGHT = 299_792_458.0
GRAVITATIONAL_CONSTANT = 6.67430e-11


def lorentz_factor(speed: float, c: float = SPEED_OF_LIGHT) -> float:
    if abs(speed) >= c:
        raise ValueError("Une vitesse matérielle doit vérifier |v| < c.")
    return 1.0 / math.sqrt(1.0 - (speed / c) ** 2)


def time_dilation(proper_time: float, speed: float) -> float:
    return lorentz_factor(speed) * proper_time


def length_contraction(proper_length: float, speed: float) -> float:
    return proper_length / lorentz_factor(speed)


def schwarzschild_radius(mass: float) -> float:
    return 2.0 * GRAVITATIONAL_CONSTANT * mass / SPEED_OF_LIGHT**2


def spacetime_interval(delta_t: float, delta_x: float) -> float:
    return SPEED_OF_LIGHT**2 * delta_t**2 - delta_x**2
