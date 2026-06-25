#!/usr/bin/env python
"""Insère des schémas conceptuels Mermaid compatibles GitHub et Markor."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Diagram:
    course: str
    name: str
    description: str
    source: str


DIAGRAMS = (
    Diagram(
        "relativite_restreinte/07_derivees_et_variations.md",
        "position-vitesse-acceleration",
        "Deux dérivations successives relient position, vitesse et accélération.",
        """flowchart LR
    X["Position x(t)"] -->|derivee par rapport au temps| V["Vitesse v(t)"]
    V -->|derivee par rapport au temps| A["Acceleration a(t)"]""",
    ),
    Diagram(
        "topos/13_categories_bases.md",
        "composition-morphismes",
        "La composition suit les flèches compatibles et se lit de droite à gauche.",
        """flowchart LR
    X["Objet X"] -->|f| Y["Objet Y"]
    Y -->|g| Z["Objet Z"]
    X -.->|"g o f"| Z""",
    ),
    Diagram(
        "topos/18_faisceaux.md",
        "recollement-faisceaux",
        "Des sections locales compatibles se recollent en une section globale unique.",
        """flowchart TD
    U1["Section sur U1"] --> C["Accord sur U1 inter U2"]
    U2["Section sur U2"] --> C
    C --> G["Section globale sur U1 union U2"]""",
    ),
    Diagram(
        "topos/19_sites_et_topologies_de_grothendieck.md",
        "site-vers-faisceaux",
        "Une topologie de Grothendieck choisit les familles couvrantes utilisées pour définir les faisceaux.",
        """flowchart LR
    C["Categorie C"] --> J["Topologie J"]
    J --> R["Familles couvrantes"]
    R --> S["Condition de recollement"]
    S --> SH["Categorie des faisceaux Sh(C,J)"]""",
    ),
    Diagram(
        "topos/21_topos_de_grothendieck.md",
        "construction-topos",
        "Un site fournit une présentation d’un topos de Grothendieck comme catégorie de faisceaux.",
        """flowchart LR
    SITE["Site (C,J)"] --> PREF["Prefaisceaux"]
    PREF -->|condition de faisceau| SH["Faisceaux Sh(C,J)"]
    SH --> TOPOS["Topos de Grothendieck"]""",
    ),
    Diagram(
        "relativite_generale/23_equations_deinstein.md",
        "geometrie-vers-einstein",
        "La métrique détermine la connexion puis la courbure, reliée au contenu matériel.",
        """flowchart LR
    G["Metrique g"] --> C["Connexion Gamma"]
    C --> R["Courbure de Riemann"]
    R --> E["Tenseur d Einstein"]
    T["Matiere-energie T"] --> EQ["Equation d Einstein"]
    E --> EQ""",
    ),
    Diagram(
        "mecanique_quantique/21_postulats_de_la_mecanique_quantique.md",
        "mesure-quantique",
        "La règle de Born transforme les amplitudes d’un état en probabilités de mesure.",
        """flowchart LR
    PSI["Etat psi"] --> AMP["Amplitudes dans la base de mesure"]
    AMP --> BORN["Modules carres"]
    BORN --> PROB["Probabilites"]
    PROB --> RESULT["Resultat de mesure"]""",
    ),
)


def block(diagram: Diagram) -> str:
    return (
        f"<!-- mermaid:{diagram.name} -->\n"
        "```mermaid\n"
        f"{diagram.source}\n"
        "```\n\n"
        f"*{diagram.description}*\n"
    )


def insert(diagram: Diagram) -> None:
    path = ROOT / diagram.course
    content = path.read_text(encoding="utf-8")
    marker = f"<!-- mermaid:{diagram.name} -->"
    rendered = block(diagram)
    if marker in content:
        pattern = (
            re.escape(marker)
            + r"\n```mermaid\n.*?\n```\n\n\*[^\n]*\*\n?"
        )
        content, count = re.subn(pattern, rendered, content, count=1, flags=re.DOTALL)
        if count != 1:
            raise RuntimeError(f"Bloc Mermaid illisible : {diagram.course}")
    else:
        heading = "## Cours détaillé\n"
        conceptual = f"## Schéma conceptuel\n\n{rendered}\n"
        if heading not in content:
            raise RuntimeError(f"Section Cours détaillé absente : {diagram.course}")
        content = content.replace(heading, conceptual + heading, 1)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for diagram in DIAGRAMS:
        insert(diagram)
    print(f"{len(DIAGRAMS)} diagrammes Mermaid insérés.")


if __name__ == "__main__":
    main()
