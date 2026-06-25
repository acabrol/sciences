from math_courses_lab.category_lab import characteristic_map, pullback
from math_courses_lab.sets_logic import equivalence_classes, truth_table


def test_implication_is_false_only_once() -> None:
    rows = truth_table()
    false_rows = [row for row in rows if not row["P_implies_Q"]]
    assert false_rows == [
        {
            "P": True,
            "Q": False,
            "not_P": False,
            "P_and_Q": False,
            "P_or_Q": True,
            "P_implies_Q": False,
        }
    ]


def test_parity_classes() -> None:
    classes = equivalence_classes(range(6), lambda a, b: (a - b) % 2 == 0)
    assert {frozenset(group) for group in classes} == {
        frozenset({0, 2, 4}),
        frozenset({1, 3, 5}),
    }


def test_pullback_and_characteristic_map() -> None:
    result = pullback(range(2), range(2), lambda x: x, lambda x: x)
    assert result == {(0, 0), (1, 1)}
    assert characteristic_map(range(3), {1}) == {0: False, 1: True, 2: False}
