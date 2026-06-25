"""Ensembles, relations, tables de vérité et graphes finis."""

from collections.abc import Callable, Iterable
from itertools import product
from typing import Hashable, TypeVar

T = TypeVar("T", bound=Hashable)


def truth_table() -> list[dict[str, bool]]:
    rows: list[dict[str, bool]] = []
    for p, q in product([False, True], repeat=2):
        rows.append(
            {
                "P": p,
                "Q": q,
                "not_P": not p,
                "P_and_Q": p and q,
                "P_or_Q": p or q,
                "P_implies_Q": (not p) or q,
            }
        )
    return rows


def equivalence_classes(elements: Iterable[T], equivalent: Callable[[T, T], bool]) -> list[set[T]]:
    remaining = set(elements)
    classes: list[set[T]] = []
    while remaining:
        representative = next(iter(remaining))
        group = {element for element in remaining if equivalent(representative, element)}
        classes.append(group)
        remaining -= group
    return classes


def power_set(elements: Iterable[T]) -> list[set[T]]:
    values = list(elements)
    return [
        {values[index] for index, selected in enumerate(mask) if selected}
        for mask in product([False, True], repeat=len(values))
    ]
