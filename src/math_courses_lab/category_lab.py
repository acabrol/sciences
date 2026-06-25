"""Modèles finis pour comprendre catégories, foncteurs et produits fibrés."""

from collections.abc import Callable, Iterable
from typing import Hashable, TypeVar

A = TypeVar("A", bound=Hashable)
B = TypeVar("B", bound=Hashable)
C = TypeVar("C", bound=Hashable)


def compose(g: Callable[[B], C], f: Callable[[A], B]) -> Callable[[A], C]:
    return lambda value: g(f(value))


def pullback(
    left: Iterable[A],
    right: Iterable[B],
    f: Callable[[A], C],
    g: Callable[[B], C],
) -> set[tuple[A, B]]:
    return {(a, b) for a in left for b in right if f(a) == g(b)}


def characteristic_map(universe: Iterable[A], subset: set[A]) -> dict[A, bool]:
    return {element: element in subset for element in universe}
