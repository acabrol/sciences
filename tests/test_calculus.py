import sympy as sp

from math_courses_lab.calculus import analyse_expression, definite_integral


def test_square_derivative() -> None:
    result = analyse_expression("x**2")
    x = sp.Symbol("x", real=True)
    assert result.derivative == 2 * x


def test_square_integral() -> None:
    assert definite_integral("x**2", 0, 2) == sp.Rational(8, 3)
