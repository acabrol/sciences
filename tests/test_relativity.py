import pytest

from math_courses_lab.relativity import (
    SPEED_OF_LIGHT,
    length_contraction,
    lorentz_factor,
    time_dilation,
)


def test_gamma_at_point_eight_c() -> None:
    speed = 0.8 * SPEED_OF_LIGHT
    assert lorentz_factor(speed) == pytest.approx(5 / 3)
    assert time_dilation(3, speed) == pytest.approx(5)
    assert length_contraction(10, speed) == pytest.approx(6)


def test_speed_limit() -> None:
    with pytest.raises(ValueError):
        lorentz_factor(SPEED_OF_LIGHT)
