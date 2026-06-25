#!/usr/bin/env python
"""Génère des graphiques SVG et les référence dans les cours concernés.

Le générateur n'utilise que la bibliothèque standard afin de fonctionner aussi
sur Termux avant l'installation de NumPy et Matplotlib.
"""

from __future__ import annotations

import html
import math
import re
import struct
import zlib
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
ASSET_ROOT = ROOT / "assets" / "cours"
WIDTH = 800
HEIGHT = 480
MARGIN = 65
COLORS = ("#2563eb", "#dc2626", "#059669", "#7c3aed")


@dataclass(frozen=True)
class Curve:
    label: str
    function: Callable[[float], float]
    color: str = COLORS[0]


@dataclass(frozen=True)
class Plot:
    course: str
    filename: str
    title: str
    x_label: str
    y_label: str
    x_range: tuple[float, float]
    y_range: tuple[float, float]
    curves: tuple[Curve, ...]
    caption: str
    verticals: tuple[tuple[float, str], ...] = ()
    horizontals: tuple[tuple[float, str], ...] = ()


def safe(function: Callable[[float], float], x: float) -> float | None:
    try:
        value = function(x)
    except (ArithmeticError, ValueError, OverflowError):
        return None
    return value if math.isfinite(value) else None


def scale_x(value: float, bounds: tuple[float, float]) -> float:
    return MARGIN + (value - bounds[0]) / (bounds[1] - bounds[0]) * (WIDTH - 2 * MARGIN)


def scale_y(value: float, bounds: tuple[float, float]) -> float:
    return HEIGHT - MARGIN - (value - bounds[0]) / (bounds[1] - bounds[0]) * (
        HEIGHT - 2 * MARGIN
    )


def tick_values(bounds: tuple[float, float], count: int = 6) -> list[float]:
    step = (bounds[1] - bounds[0]) / count
    return [bounds[0] + index * step for index in range(count + 1)]


def format_tick(value: float) -> str:
    if abs(value) >= 1000 or (0 < abs(value) < 0.01):
        return f"{value:.1e}"
    return f"{value:.2f}".rstrip("0").rstrip(".")


def curve_path(plot: Plot, curve: Curve) -> str:
    commands: list[str] = []
    drawing = False
    for index in range(900):
        x = plot.x_range[0] + index / 899 * (plot.x_range[1] - plot.x_range[0])
        y = safe(curve.function, x)
        if y is None or y < plot.y_range[0] or y > plot.y_range[1]:
            drawing = False
            continue
        command = "L" if drawing else "M"
        commands.append(f"{command}{scale_x(x, plot.x_range):.2f},{scale_y(y, plot.y_range):.2f}")
        drawing = True
    return " ".join(commands)


def render(plot: Plot) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" '
            f'viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">'
        ),
        f"<title id=\"title\">{html.escape(plot.title)}</title>",
        f"<desc id=\"desc\">{html.escape(plot.caption)}</desc>",
        '<rect width="100%" height="100%" fill="#ffffff"/>',
        '<g stroke="#e5e7eb" stroke-width="1">',
    ]
    for value in tick_values(plot.x_range):
        x = scale_x(value, plot.x_range)
        lines.append(f'<line x1="{x:.2f}" y1="{MARGIN}" x2="{x:.2f}" y2="{HEIGHT-MARGIN}"/>')
    for value in tick_values(plot.y_range):
        y = scale_y(value, plot.y_range)
        lines.append(f'<line x1="{MARGIN}" y1="{y:.2f}" x2="{WIDTH-MARGIN}" y2="{y:.2f}"/>')
    lines.append("</g>")
    lines.append(
        f'<rect x="{MARGIN}" y="{MARGIN}" width="{WIDTH-2*MARGIN}" height="{HEIGHT-2*MARGIN}" '
        'fill="none" stroke="#111827" stroke-width="1.5"/>'
    )
    if plot.x_range[0] <= 0 <= plot.x_range[1]:
        x0 = scale_x(0, plot.x_range)
        lines.append(
            f'<line x1="{x0:.2f}" y1="{MARGIN}" x2="{x0:.2f}" y2="{HEIGHT-MARGIN}" '
            'stroke="#6b7280" stroke-width="1.3"/>'
        )
    if plot.y_range[0] <= 0 <= plot.y_range[1]:
        y0 = scale_y(0, plot.y_range)
        lines.append(
            f'<line x1="{MARGIN}" y1="{y0:.2f}" x2="{WIDTH-MARGIN}" y2="{y0:.2f}" '
            'stroke="#6b7280" stroke-width="1.3"/>'
        )
    for value, label in plot.verticals:
        x = scale_x(value, plot.x_range)
        lines.append(
            f'<line x1="{x:.2f}" y1="{MARGIN}" x2="{x:.2f}" y2="{HEIGHT-MARGIN}" '
            'stroke="#d97706" stroke-width="1.5" stroke-dasharray="7 5"/>'
        )
        lines.append(
            f'<text x="{x+5:.2f}" y="{MARGIN+18}" font-size="13" fill="#92400e">'
            f"{html.escape(label)}</text>"
        )
    for value, label in plot.horizontals:
        y = scale_y(value, plot.y_range)
        lines.append(
            f'<line x1="{MARGIN}" y1="{y:.2f}" x2="{WIDTH-MARGIN}" y2="{y:.2f}" '
            'stroke="#d97706" stroke-width="1.5" stroke-dasharray="7 5"/>'
        )
        lines.append(
            f'<text x="{WIDTH-MARGIN-90}" y="{y-6:.2f}" font-size="13" fill="#92400e">'
            f"{html.escape(label)}</text>"
        )
    for curve in plot.curves:
        lines.append(
            f'<path d="{curve_path(plot, curve)}" fill="none" stroke="{curve.color}" '
            'stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
        )
    lines.append(f'<text x="{WIDTH/2}" y="30" text-anchor="middle" font-size="21" '
                 f'font-family="sans-serif" font-weight="600">{html.escape(plot.title)}</text>')
    lines.append(
        f'<text x="{WIDTH/2}" y="{HEIGHT-12}" text-anchor="middle" font-size="15" '
        f'font-family="sans-serif">{html.escape(plot.x_label)}</text>'
    )
    lines.append(
        f'<text x="18" y="{HEIGHT/2}" text-anchor="middle" font-size="15" '
        f'font-family="sans-serif" transform="rotate(-90 18 {HEIGHT/2})">'
        f"{html.escape(plot.y_label)}</text>"
    )
    for value in tick_values(plot.x_range):
        x = scale_x(value, plot.x_range)
        lines.append(
            f'<text x="{x:.2f}" y="{HEIGHT-MARGIN+22}" text-anchor="middle" '
            f'font-size="12" font-family="sans-serif">{format_tick(value)}</text>'
        )
    for value in tick_values(plot.y_range):
        y = scale_y(value, plot.y_range)
        lines.append(
            f'<text x="{MARGIN-10}" y="{y+4:.2f}" text-anchor="end" '
            f'font-size="12" font-family="sans-serif">{format_tick(value)}</text>'
        )
    legend_x = MARGIN + 12
    legend_y = MARGIN + 18
    for index, curve in enumerate(plot.curves):
        y = legend_y + index * 22
        lines.append(
            f'<line x1="{legend_x}" y1="{y}" x2="{legend_x+28}" y2="{y}" '
            f'stroke="{curve.color}" stroke-width="3"/>'
        )
        lines.append(
            f'<text x="{legend_x+36}" y="{y+4}" font-size="13" font-family="sans-serif">'
            f"{html.escape(curve.label)}</text>"
        )
    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def rgb(hex_color: str) -> tuple[int, int, int]:
    value = hex_color.removeprefix("#")
    return tuple(int(value[index : index + 2], 16) for index in (0, 2, 4))  # type: ignore[return-value]


class Raster:
    """Petit moteur raster sans dépendance externe, suffisant pour les courbes."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height
        self.pixels = bytearray([255] * width * height * 3)

    def point(self, x: int, y: int, color: tuple[int, int, int], radius: int = 1) -> None:
        for offset_y in range(-radius, radius + 1):
            for offset_x in range(-radius, radius + 1):
                px, py = x + offset_x, y + offset_y
                if 0 <= px < self.width and 0 <= py < self.height:
                    index = (py * self.width + px) * 3
                    self.pixels[index : index + 3] = bytes(color)

    def line(
        self,
        x0: float,
        y0: float,
        x1: float,
        y1: float,
        color: tuple[int, int, int],
        width: int = 1,
    ) -> None:
        dx = x1 - x0
        dy = y1 - y0
        steps = max(1, int(max(abs(dx), abs(dy))))
        for step in range(steps + 1):
            ratio = step / steps
            self.point(
                round(x0 + dx * ratio),
                round(y0 + dy * ratio),
                color,
                max(0, width // 2),
            )

    def png(self) -> bytes:
        raw = bytearray()
        stride = self.width * 3
        for row in range(self.height):
            raw.append(0)
            start = row * stride
            raw.extend(self.pixels[start : start + stride])

        def chunk(kind: bytes, data: bytes) -> bytes:
            return (
                struct.pack(">I", len(data))
                + kind
                + data
                + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
            )

        header = struct.pack(">IIBBBBB", self.width, self.height, 8, 2, 0, 0, 0)
        return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(
            b"IDAT", zlib.compress(bytes(raw), level=9)
        ) + chunk(b"IEND", b"")


def render_png(plot: Plot) -> bytes:
    canvas = Raster(WIDTH, HEIGHT)
    grid = rgb("#e5e7eb")
    border = rgb("#111827")
    axis = rgb("#6b7280")
    guide = rgb("#d97706")
    for value in tick_values(plot.x_range):
        x = scale_x(value, plot.x_range)
        canvas.line(x, MARGIN, x, HEIGHT - MARGIN, grid)
    for value in tick_values(plot.y_range):
        y = scale_y(value, plot.y_range)
        canvas.line(MARGIN, y, WIDTH - MARGIN, y, grid)
    canvas.line(MARGIN, MARGIN, WIDTH - MARGIN, MARGIN, border)
    canvas.line(MARGIN, HEIGHT - MARGIN, WIDTH - MARGIN, HEIGHT - MARGIN, border)
    canvas.line(MARGIN, MARGIN, MARGIN, HEIGHT - MARGIN, border)
    canvas.line(WIDTH - MARGIN, MARGIN, WIDTH - MARGIN, HEIGHT - MARGIN, border)
    if plot.x_range[0] <= 0 <= plot.x_range[1]:
        x0 = scale_x(0, plot.x_range)
        canvas.line(x0, MARGIN, x0, HEIGHT - MARGIN, axis)
    if plot.y_range[0] <= 0 <= plot.y_range[1]:
        y0 = scale_y(0, plot.y_range)
        canvas.line(MARGIN, y0, WIDTH - MARGIN, y0, axis)
    for value, _label in plot.verticals:
        x = scale_x(value, plot.x_range)
        canvas.line(x, MARGIN, x, HEIGHT - MARGIN, guide, 2)
    for value, _label in plot.horizontals:
        y = scale_y(value, plot.y_range)
        canvas.line(MARGIN, y, WIDTH - MARGIN, y, guide, 2)
    for curve in plot.curves:
        previous: tuple[float, float] | None = None
        for index in range(1400):
            x = plot.x_range[0] + index / 1399 * (plot.x_range[1] - plot.x_range[0])
            y = safe(curve.function, x)
            if y is None or not plot.y_range[0] <= y <= plot.y_range[1]:
                previous = None
                continue
            current = (scale_x(x, plot.x_range), scale_y(y, plot.y_range))
            if previous is not None:
                canvas.line(*previous, *current, rgb(curve.color), 3)
            previous = current
    return canvas.png()


def plots() -> tuple[Plot, ...]:
    gamma = lambda beta: 1 / math.sqrt(1 - beta * beta)
    return (
        Plot("topos/02_fonctions_images_antecedents.md", "topos/fonction_affine.png",
             "Image et antécédent pour f(x)=2x+3", "x", "f(x)", (-3, 5), (-4, 14),
             (Curve("f(x)=2x+3", lambda x: 2*x+3),), "La courbe permet de lire images et antécédents."),
        Plot("topos/03_proportionnalite_et_fonctions_lineaires.md", "topos/proportionnalite.png",
             "Fonction de proportionnalité", "quantité x", "prix f(x)", (0, 10), (0, 25),
             (Curve("f(x)=2,5x", lambda x: 2.5*x),), "Une proportionnalité est une droite passant par l’origine."),
        Plot("topos/04_fonctions_reelles.md", "topos/composition_fonctions.png",
             "Composition de fonctions", "x", "valeur", (-3, 3), (-1, 17),
             (Curve("g∘f=(x+1)²", lambda x: (x+1)**2), Curve("f∘g=x²+1", lambda x: x*x+1, COLORS[1])),
             "L’ordre de composition change généralement le résultat."),
        Plot("relativite_restreinte/04_fonctions_et_graphiques.md", "relativite_restreinte/position_temps.png",
             "Position x(t)=3t+2", "temps t (s)", "position x (m)", (0, 5), (0, 18),
             (Curve("x(t)=3t+2", lambda t: 3*t+2),), "La pente constante représente la vitesse."),
        Plot("relativite_restreinte/06_trigonometrie.md", "relativite_restreinte/sinus_cosinus.png",
             "Sinus et cosinus", "angle θ (rad)", "valeur", (-2*math.pi, 2*math.pi), (-1.2, 1.2),
             (Curve("sin θ", math.sin), Curve("cos θ", math.cos, COLORS[1])), "Fonctions trigonométriques périodiques."),
        Plot("relativite_restreinte/07_derivees_et_variations.md", "relativite_restreinte/derivee_carre.png",
             "Fonction carré et sa dérivée", "x", "valeur", (-3, 3), (-6, 10),
             (Curve("f(x)=x²", lambda x: x*x), Curve("f'(x)=2x", lambda x: 2*x, COLORS[1])),
             "La dérivée donne la pente de la fonction d’origine."),
        Plot("relativite_restreinte/10_ondes_et_lumiere.md", "relativite_restreinte/onde.png",
             "Onde sinusoïdale", "position x", "amplitude", (0, 4*math.pi), (-1.2, 1.2),
             (Curve("sin x", math.sin),), "La longueur d’onde est la période spatiale."),
        Plot("relativite_restreinte/11_temps_et_relativite_restreinte.md", "relativite_restreinte/facteur_lorentz.png",
             "Facteur de Lorentz", "β=v/c", "γ", (0, 0.98), (1, 5.2),
             (Curve("γ=1/√(1-β²)", gamma),), "Le facteur croît fortement lorsque la vitesse approche c."),
        Plot("relativite_restreinte/12_calcul_differentiel_et_integral.md", "relativite_restreinte/integrale_carre.png",
             "Fonction intégrée f(x)=x²", "x", "f(x)", (0, 2), (0, 4.5),
             (Curve("f(x)=x²", lambda x: x*x),), "L’intégrale cumule l’aire algébrique sous la courbe."),
        Plot("relativite_restreinte/19_dilatation_du_temps_et_contraction_des_longueurs.md",
             "relativite_restreinte/dilatation_contraction.png", "Dilatation du temps et contraction des longueurs",
             "β=v/c", "facteur relatif", (0, 0.95), (0, 3.3),
             (Curve("Δt/Δτ=γ", gamma), Curve("L/L₀=1/γ", lambda b: 1/gamma(b), COLORS[1])),
             "Le temps mesuré augmente tandis que la longueur mesurée diminue."),
        Plot("relativite_restreinte/20_diagrammes_despace_temps.md", "relativite_restreinte/cone_lumiere.png",
             "Cône de lumière en 1+1 dimensions", "x", "ct", (-4, 4), (-4, 4),
             (Curve("lumière vers +x", lambda x: x), Curve("lumière vers -x", lambda x: -x, COLORS[1])),
             "Les trajectoires lumineuses délimitent le cône causal."),
        Plot("relativite_restreinte/23_dynamique_relativiste.md", "relativite_restreinte/energie_impulsion.png",
             "Relation énergie-impulsion (m=c=1)", "impulsion p", "énergie E", (-4, 4), (0, 4.5),
             (Curve("E=√(p²+1)", lambda p: math.sqrt(p*p+1)),), "L’énergie minimale au repos vaut mc²."),
        Plot("relativite_generale/04_fonctions_et_graphiques.md", "relativite_generale/inverse_carre.png",
             "Décroissance en 1/r²", "distance r", "champ relatif", (0.5, 5), (0, 4.2),
             (Curve("g(r)=1/r²", lambda r: 1/(r*r)),), "Le champ gravitationnel diminue comme l’inverse du carré."),
        Plot("relativite_generale/09_gravitation_newtonienne.md", "relativite_generale/potentiel_gravitationnel.png",
             "Potentiel gravitationnel relatif", "distance r", "Φ(r)", (0.4, 5), (-2.6, 0.2),
             (Curve("Φ=-1/r", lambda r: -1/r),), "Le potentiel tend vers zéro loin de la masse."),
        Plot("relativite_generale/14_equations_differentielles.md", "relativite_generale/croissance_exponentielle.png",
             "Solution de y'=2y", "temps t", "y(t)", (0, 2), (0, 55),
             (Curve("y=exp(2t)", lambda t: math.exp(2*t)),), "Une dérivée proportionnelle à y produit une exponentielle."),
        Plot("relativite_generale/24_solution_de_schwarzschild.md", "relativite_generale/facteur_schwarzschild.png",
             "Facteur métrique de Schwarzschild", "r/rₛ", "1-rₛ/r", (1.01, 8), (0, 1.05),
             (Curve("1-1/r", lambda r: 1-1/r),), "Le facteur s’annule à l’horizon r=rₛ.", verticals=((1.01, "horizon"),)),
        Plot("relativite_generale/26_trous_noirs.md", "relativite_generale/rayon_schwarzschild.png",
             "Rayon de Schwarzschild", "masse M/M☉", "rayon rₛ (km)", (0, 20), (0, 60),
             (Curve("rₛ≈2,95 M", lambda mass: 2.95*mass),), "Le rayon de Schwarzschild est proportionnel à la masse."),
        Plot("relativite_generale/27_cosmologie_relativiste.md", "relativite_generale/facteur_echelle.png",
             "Exemples de facteurs d’échelle", "temps normalisé", "a(t)", (0.02, 3), (0, 3.2),
             (Curve("matière: t^(2/3)", lambda t: t**(2/3)), Curve("expansion exponentielle", lambda t: math.exp(0.35*(t-1)), COLORS[1])),
             "Le facteur d’échelle décrit l’évolution des distances cosmiques."),
        Plot("relativite_generale/28_ondes_gravitationnelles.md", "relativite_generale/onde_gravitationnelle.png",
             "Deux polarisations d’une onde gravitationnelle", "phase", "amplitude h", (0, 4*math.pi), (-1.2, 1.2),
             (Curve("h+", math.sin), Curve("h×", math.cos, COLORS[1])), "Les deux polarisations sont déphasées."),
        Plot("mecanique_quantique/03_proportionnalite.md", "mecanique_quantique/energie_frequence.png",
             "Énergie d’un photon E=hν", "fréquence normalisée ν", "énergie normalisée E", (0, 5), (0, 5),
             (Curve("E=ν (unités h=1)", lambda nu: nu),), "L’énergie du photon est proportionnelle à sa fréquence."),
        Plot("mecanique_quantique/04_fonctions_et_graphiques.md", "mecanique_quantique/potentiel_harmonique.png",
             "Potentiel harmonique V(x)=x²", "position x", "potentiel V", (-3, 3), (0, 9.5),
             (Curve("V(x)=x²", lambda x: x*x),), "Le minimum du potentiel se trouve en x=0."),
        Plot("mecanique_quantique/08_derivees_et_integrales.md", "mecanique_quantique/derivee_integrale.png",
             "Dérivée et primitive de x²", "x", "valeur", (-2, 2), (-4, 4),
             (Curve("f=x²", lambda x: x*x), Curve("f'=2x", lambda x: 2*x, COLORS[1]), Curve("F=x³/3", lambda x: x**3/3, COLORS[2])),
             "La dérivée mesure une pente et la primitive inverse la dérivation."),
        Plot("mecanique_quantique/11_ondes.md", "mecanique_quantique/onde_dephasage.png",
             "Ondes et déphasage", "position x", "amplitude", (0, 4*math.pi), (-1.2, 1.2),
             (Curve("sin x", math.sin), Curve("sin(x+π/2)", lambda x: math.sin(x+math.pi/2), COLORS[1])),
             "La phase décale les maxima sans changer la longueur d’onde."),
        Plot("mecanique_quantique/12_lumiere_et_photons.md", "mecanique_quantique/energie_longueur_onde.png",
             "Énergie du photon en fonction de λ", "longueur d’onde λ (nm)", "énergie E (eV)", (200, 1000), (0, 6.5),
             (Curve("E≈1240/λ", lambda wavelength: 1240/wavelength),), "Les petites longueurs d’onde correspondent aux grandes énergies."),
        Plot("mecanique_quantique/13_introduction_aux_idees_quantiques.md", "mecanique_quantique/incertitude.png",
             "Relation d’incertitude normalisée", "incertitude Δx", "minimum de Δp", (0.15, 5), (0, 3.5),
             (Curve("Δp=1/(2Δx)", lambda dx: 1/(2*dx)),), "Réduire l’incertitude de position augmente celle d’impulsion."),
        Plot("mecanique_quantique/16_equations_differentielles.md", "mecanique_quantique/decroissance_exponentielle.png",
             "Solution de y'=-ky", "temps t", "y(t)", (0, 6), (0, 1.05),
             (Curve("y=exp(-t)", lambda t: math.exp(-t)),), "La quantité décroît d’une même proportion par unité de temps."),
        Plot("mecanique_quantique/22_fonction_donde.md", "mecanique_quantique/fonction_onde_probabilite.png",
             "Fonction d’onde et densité de probabilité", "position x", "amplitude", (-4, 4), (-1.1, 1.1),
             (Curve("ψ=e^(-x²/2) cos(3x)", lambda x: math.exp(-x*x/2)*math.cos(3*x)),
              Curve("|ψ|²", lambda x: (math.exp(-x*x/2)*math.cos(3*x))**2, COLORS[1])),
             "Le module carré de la fonction d’onde est une densité de probabilité."),
        Plot("mecanique_quantique/24_puits_barriere_et_effet_tunnel.md", "mecanique_quantique/effet_tunnel.png",
             "Transmission par effet tunnel", "largeur normalisée a", "probabilité T", (0, 4), (0, 1.05),
             (Curve("T=exp(-2a)", lambda a: math.exp(-2*a)),), "La transmission décroît exponentiellement avec la largeur."),
        Plot("mecanique_quantique/25_oscillateur_harmonique_quantique.md", "mecanique_quantique/niveaux_oscillateur.png",
             "Potentiel et niveaux de l’oscillateur", "position x", "énergie", (-3, 3), (0, 5.5),
             (Curve("V=x²/2", lambda x: x*x/2),), "Les niveaux d’énergie sont régulièrement espacés.",
             horizontals=((0.5, "E₀"), (1.5, "E₁"), (2.5, "E₂"), (3.5, "E₃"), (4.5, "E₄"))),
        Plot("mecanique_quantique/28_particule_dans_un_potentiel_central.md", "mecanique_quantique/niveaux_hydrogene.png",
             "Niveaux d’énergie de l’hydrogène", "nombre quantique n", "énergie Eₙ (eV)", (1, 8), (-14, 0.5),
             (Curve("Eₙ=-13,6/n²", lambda n: -13.6/(n*n)),), "Les niveaux se rapprochent de zéro lorsque n augmente."),
        Plot("mecanique_quantique/33_theorie_quantique_de_linformation.md", "mecanique_quantique/qubit_probabilites.png",
             "Probabilités d’un qubit cosθ|0⟩+sinθ|1⟩", "angle θ", "probabilité", (0, math.pi/2), (0, 1.05),
             (Curve("P(0)=cos²θ", lambda t: math.cos(t)**2), Curve("P(1)=sin²θ", lambda t: math.sin(t)**2, COLORS[1])),
             "Les probabilités sont les modules carrés des amplitudes."),
        Plot("mecanique_quantique/34_mecanique_quantique_relativiste.md", "mecanique_quantique/dispersion_relativiste.png",
             "Dispersion relativiste (m=c=1)", "impulsion p", "énergie E", (-4, 4), (-4.5, 4.5),
             (Curve("E positive", lambda p: math.sqrt(p*p+1)), Curve("E négative", lambda p: -math.sqrt(p*p+1), COLORS[1])),
             "L’équation relativiste possède des branches d’énergie positive et négative."),
        Plot("relativite_restreinte/08_mecanique_classique_mouvement.md", "relativite_restreinte/trajectoire_acceleree.png",
             "Mouvement uniformément accéléré", "temps t", "position et vitesse", (0, 4), (0, 16.5),
             (Curve("x(t)=t²", lambda t: t*t), Curve("v(t)=2t", lambda t: 2*t, COLORS[1])),
             "La dérivée de la position donne la vitesse."),
        Plot("relativite_generale/07_derivees_et_variations.md", "relativite_generale/derivee_carre.png",
             "Fonction carré et sa dérivée", "x", "valeur", (-3, 3), (-6, 10),
             (Curve("f(x)=x²", lambda x: x*x), Curve("f'(x)=2x", lambda x: 2*x, COLORS[1])),
             "La dérivée représente la pente locale de la fonction."),
        Plot("relativite_generale/08_mecanique_classique.md", "relativite_generale/trajectoire_acceleree.png",
             "Position, vitesse et accélération", "temps t", "valeur", (0, 4), (0, 16.5),
             (Curve("x=t²", lambda t: t*t), Curve("v=2t", lambda t: 2*t, COLORS[1]), Curve("a=2", lambda _t: 2, COLORS[2])),
             "Les dérivations successives donnent vitesse puis accélération."),
        Plot("relativite_generale/10_ondes_et_lumiere.md", "relativite_generale/onde_lumineuse.png",
             "Onde lumineuse sinusoïdale", "position x", "amplitude", (0, 4*math.pi), (-1.2, 1.2),
             (Curve("sin x", math.sin),), "La période spatiale représente la longueur d’onde."),
        Plot("relativite_generale/11_relativite_restreinte.md", "relativite_generale/facteur_lorentz.png",
             "Facteur de Lorentz", "β=v/c", "γ", (0, 0.98), (1, 5.2),
             (Curve("γ=1/√(1-β²)", gamma),), "Les effets relativistes augmentent près de la vitesse de la lumière."),
        Plot("mecanique_quantique/06_trigonometrie.md", "mecanique_quantique/sinus_cosinus.png",
             "Sinus et cosinus", "angle θ", "valeur", (-2*math.pi, 2*math.pi), (-1.2, 1.2),
             (Curve("sin θ", math.sin), Curve("cos θ", math.cos, COLORS[1])),
             "Les deux fonctions ont même période et sont déphasées."),
        Plot("mecanique_quantique/07_nombres_complexes.md", "mecanique_quantique/cercle_complexe.png",
             "Cercle unité complexe", "partie réelle", "partie imaginaire", (-1.2, 1.2), (-1.2, 1.2),
             (Curve("demi-cercle supérieur", lambda x: math.sqrt(max(0, 1-x*x))),
              Curve("demi-cercle inférieur", lambda x: -math.sqrt(max(0, 1-x*x)), COLORS[1])),
             "Le nombre exp(iθ) parcourt le cercle unité."),
        Plot("mecanique_quantique/10_mecanique_classique.md", "mecanique_quantique/force_potentiel.png",
             "Potentiel harmonique et force de rappel", "position x", "valeur", (-3, 3), (-4, 5),
             (Curve("V=x²/2", lambda x: x*x/2), Curve("F=-x", lambda x: -x, COLORS[1])),
             "La force est l’opposé de la pente du potentiel."),
        Plot("mecanique_quantique/14_analyse_reelle.md", "mecanique_quantique/exponentielle_decroissante.png",
             "Exponentielle décroissante", "x", "exp(-x)", (0, 6), (0, 1.05),
             (Curve("exp(-x)", lambda x: math.exp(-x)),), "La fonction tend vers zéro sans l’atteindre."),
        Plot("mecanique_quantique/19_series_et_transformee_de_fourier.md", "mecanique_quantique/superposition_fourier.png",
             "Superposition de modes de Fourier", "x", "amplitude", (0, 4*math.pi), (-1.8, 1.8),
             (Curve("sin x", math.sin), Curve("0,5 sin 3x", lambda x: 0.5*math.sin(3*x), COLORS[1]),
              Curve("somme", lambda x: math.sin(x)+0.5*math.sin(3*x), COLORS[2])),
             "Une fonction peut être reconstruite par superposition de modes."),
        Plot("mecanique_quantique/20_physique_atomique_experimentale.md", "mecanique_quantique/de_broglie.png",
             "Longueur d’onde de de Broglie", "impulsion normalisée p", "longueur d’onde λ", (0.2, 5), (0, 5.2),
             (Curve("λ=1/p (h=1)", lambda p: 1/p),), "Une impulsion plus grande correspond à une longueur d’onde plus courte."),
        Plot("mecanique_quantique/31_intrication_quantique.md", "mecanique_quantique/correlations_bell.png",
             "Corrélations idéales d’un état de Bell", "angle relatif θ", "corrélation", (0, math.pi), (-1.1, 1.1),
             (Curve("corrélation cos(2θ)", lambda t: math.cos(2*t)),),
             "Les corrélations varient avec l’orientation relative des mesures."),
        Plot("mecanique_quantique/36_interpretations_de_la_mecanique_quantique.md", "mecanique_quantique/regle_born.png",
             "Règle de Born pour un qubit", "angle θ", "probabilité", (0, math.pi/2), (0, 1.05),
             (Curve("P(0)=cos²θ", lambda t: math.cos(t)**2), Curve("P(1)=sin²θ", lambda t: math.sin(t)**2, COLORS[1])),
             "Toutes les interprétations doivent reproduire les mêmes probabilités."),
    )


def write_assets(specifications: tuple[Plot, ...]) -> None:
    for plot in specifications:
        target = ASSET_ROOT / plot.filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(render_png(plot))


def update_markdown(specifications: tuple[Plot, ...]) -> None:
    for plot in specifications:
        course = ROOT / plot.course
        text = course.read_text(encoding="utf-8")
        relative = Path("..") / "assets" / "cours" / plot.filename
        marker = f"<!-- graphique:{plot.filename} -->"
        color_names = ("bleu", "rouge", "vert", "violet")
        legend = "; ".join(
            f"{color_names[index]} — {curve.label}" for index, curve in enumerate(plot.curves)
        )
        block = (
            f"{marker}\n"
            f"![{plot.title}]({relative.as_posix()})\n\n"
            f"*{plot.caption} Courbes : {legend}.*\n"
        )
        if marker in text:
            pattern = (
                re.escape(marker)
                + r"\n!\[[^\n]*\]\([^\n]*\)\n\n\*[^\n]*\*\n?"
            )
            text, replacements = re.subn(pattern, block, text, count=1)
            if replacements != 1:
                raise RuntimeError(f"Bloc graphique illisible : {plot.course}")
        else:
            heading = "## Exemple guidé\n"
            if heading not in text:
                raise RuntimeError(f"Section Exemple guidé absente : {plot.course}")
            text = text.replace(heading, heading + "\n" + block, 1)
        course.write_text(text, encoding="utf-8")


def main() -> None:
    specifications = plots()
    write_assets(specifications)
    update_markdown(specifications)
    print(f"{len(specifications)} graphiques générés et intégrés.")


if __name__ == "__main__":
    main()
