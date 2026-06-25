"""Calcul avec unités physiques grâce à Pint."""

from pint import UnitRegistry

ureg = UnitRegistry()
Q_ = ureg.Quantity


def speed(distance: str, duration: str) -> str:
    value = Q_(distance) / Q_(duration)
    return f"{value.to('meter / second'):~P}"
