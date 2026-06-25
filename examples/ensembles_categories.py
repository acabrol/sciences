"""Ensembles finis, implication et produit fibré."""

from math_courses_lab.category_lab import characteristic_map, pullback
from math_courses_lab.sets_logic import equivalence_classes, truth_table

print("Table de vérité :", truth_table())
print("Classes de parité :", equivalence_classes(range(8), lambda a, b: (a - b) % 2 == 0))
print("Fonction caractéristique :", characteristic_map(range(5), {1, 3}))
print(
    "Produit fibré par parité :",
    pullback(range(4), range(4), lambda value: value % 2, lambda value: value % 2),
)
