"""Exemples numériques de relativité."""

from math_courses_lab.relativity import (
    SPEED_OF_LIGHT,
    length_contraction,
    schwarzschild_radius,
    time_dilation,
)

speed = 0.8 * SPEED_OF_LIGHT
print("Durée mesurée :", time_dilation(3.0, speed), "s")
print("Longueur mesurée :", length_contraction(10.0, speed), "m")
print("Rayon de Schwarzschild solaire :", schwarzschild_radius(1.98847e30), "m")
