"""Calcul symbolique : dérivées, intégrales, limites et séries."""

from dataclasses import dataclass

import sympy as sp


@dataclass(frozen=True)
class CalculusResult:
    expression: sp.Expr
    derivative: sp.Expr
    integral: sp.Expr


def analyse_expression(expression: str, variable: str = "x") -> CalculusResult:
    """Analyse une expression SymPy sûre pour une utilisation locale."""
    symbol = sp.Symbol(variable, real=True)
    expr = sp.sympify(expression, locals={variable: symbol})
    return CalculusResult(
        expression=expr,
        derivative=sp.simplify(sp.diff(expr, symbol)),
        integral=sp.integrate(expr, symbol),
    )


def taylor_series(expression: str, order: int, variable: str = "x") -> sp.Expr:
    symbol = sp.Symbol(variable, real=True)
    expr = sp.sympify(expression, locals={variable: symbol})
    return sp.series(expr, symbol, 0, order).removeO()


def definite_integral(expression: str, lower: float, upper: float) -> sp.Expr:
    x = sp.Symbol("x", real=True)
    expr = sp.sympify(expression, locals={"x": x})
    return sp.integrate(expr, (x, lower, upper))
