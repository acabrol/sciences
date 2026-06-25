"""Exemples de dérivation, intégration et développement limité."""

from math_courses_lab.calculus import analyse_expression, definite_integral, taylor_series

result = analyse_expression("x**3 - 2*x + sin(x)")
print("Dérivée :", result.derivative)
print("Primitive :", result.integral)
print("Intégrale de x² entre 0 et 2 :", definite_integral("x**2", 0, 2))
print("Série de exp(x) :", taylor_series("exp(x)", 6))
