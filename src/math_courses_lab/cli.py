"""Interface en ligne de commande du laboratoire."""

import argparse
import importlib.util
import json
import platform
import sys
from pathlib import Path


def _doctor() -> int:
    packages = [
        "numpy",
        "scipy",
        "sympy",
        "matplotlib",
        "pandas",
        "networkx",
        "pint",
        "jupyterlab",
        "qutip",
        "z3",
    ]
    print(f"Python {platform.python_version()} — {sys.executable}")
    for package in packages:
        installed = importlib.util.find_spec(package) is not None
        print(f"{'OK' if installed else '--'} {package}")
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mathlab",
        description="Calculs et visualisations pour les cours du dépôt.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("doctor", help="Vérifie les bibliothèques disponibles.")

    calculus = subparsers.add_parser("calculus", help="Dérive et intègre une expression.")
    calculus.add_argument("expression", help='Expression SymPy, par exemple "x**2 + sin(x)".')
    calculus.add_argument("--variable", default="x")

    gallery = subparsers.add_parser("gallery", help="Génère une galerie de figures PNG.")
    gallery.add_argument("--output", type=Path, default=Path("assets/generated"))

    relativity = subparsers.add_parser("relativity", help="Calcule les effets relativistes.")
    relativity.add_argument("--beta", type=float, required=True, help="Rapport v/c, avec |beta| < 1.")
    relativity.add_argument("--proper-time", type=float, default=1.0)
    relativity.add_argument("--proper-length", type=float, default=1.0)

    subparsers.add_parser("truth-table", help="Affiche la table de vérité de P et Q.")
    return parser


def main() -> int:
    args = _build_parser().parse_args()
    if args.command == "doctor":
        return _doctor()
    if args.command == "calculus":
        from math_courses_lab.calculus import analyse_expression

        result = analyse_expression(args.expression, args.variable)
        print(f"Expression : {result.expression}")
        print(f"Dérivée   : {result.derivative}")
        print(f"Primitive : {result.integral} + C")
        return 0
    if args.command == "gallery":
        from math_courses_lab.gallery import generate_gallery

        files = generate_gallery(args.output)
        for file in files:
            print(file)
        return 0
    if args.command == "relativity":
        from math_courses_lab.relativity import (
            SPEED_OF_LIGHT,
            length_contraction,
            lorentz_factor,
            time_dilation,
        )

        speed = args.beta * SPEED_OF_LIGHT
        payload = {
            "beta": args.beta,
            "gamma": lorentz_factor(speed),
            "dilated_time": time_dilation(args.proper_time, speed),
            "contracted_length": length_contraction(args.proper_length, speed),
        }
        print(json.dumps(payload, indent=2))
        return 0
    if args.command == "truth-table":
        from math_courses_lab.sets_logic import truth_table

        for row in truth_table():
            print(row)
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
