#!/usr/bin/env python
"""Génère des schémas géométriques PNG compatibles GitHub et Markor."""

from __future__ import annotations

import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from generate_course_graphs import Raster, rgb  # noqa: E402

WIDTH = 800
HEIGHT = 480
INK = rgb("#111827")
GRID = rgb("#dbe4f0")
BLUE = rgb("#2563eb")
RED = rgb("#dc2626")
GREEN = rgb("#059669")
ORANGE = rgb("#d97706")
PURPLE = rgb("#7c3aed")


FONT = {
    "0": ("111", "101", "101", "101", "111"),
    "1": ("010", "110", "010", "010", "111"),
    "2": ("111", "001", "111", "100", "111"),
    "3": ("111", "001", "111", "001", "111"),
    "4": ("101", "101", "111", "001", "001"),
    "5": ("111", "100", "111", "001", "111"),
    "6": ("111", "100", "111", "101", "111"),
    "7": ("111", "001", "010", "010", "010"),
    "8": ("111", "101", "111", "101", "111"),
    "9": ("111", "101", "111", "001", "111"),
    "A": ("010", "101", "111", "101", "101"),
    "B": ("110", "101", "110", "101", "110"),
    "C": ("011", "100", "100", "100", "011"),
    "E": ("111", "100", "110", "100", "111"),
    "F": ("111", "100", "110", "100", "100"),
    "G": ("011", "100", "101", "101", "011"),
    "I": ("111", "010", "010", "010", "111"),
    "J": ("001", "001", "001", "101", "010"),
    "K": ("101", "101", "110", "101", "101"),
    "L": ("100", "100", "100", "100", "111"),
    "M": ("10001", "11011", "10101", "10001", "10001"),
    "N": ("1001", "1101", "1011", "1001", "1001"),
    "O": ("010", "101", "101", "101", "010"),
    "P": ("110", "101", "110", "100", "100"),
    "Q": ("010", "101", "101", "011", "001"),
    "X": ("101", "101", "010", "101", "101"),
    "Y": ("101", "101", "010", "010", "010"),
    "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
    "D": ("110", "101", "101", "101", "110"),
    "H": ("101", "101", "111", "101", "101"),
    "T": ("111", "010", "010", "010", "010"),
    "U": ("101", "101", "101", "101", "111"),
    "V": ("101", "101", "101", "101", "010"),
    "W": ("10001", "10001", "10101", "11011", "10001"),
    "Z": ("111", "001", "010", "100", "111"),
    "+": ("000", "010", "111", "010", "000"),
    "-": ("000", "000", "111", "000", "000"),
    "=": ("000", "111", "000", "111", "000"),
    "/": ("001", "001", "010", "100", "100"),
    "^": ("010", "101", "000", "000", "000"),
    "(": ("010", "100", "100", "100", "010"),
    ")": ("010", "001", "001", "001", "010"),
    ",": ("000", "000", "000", "010", "100"),
    ".": ("000", "000", "000", "000", "010"),
    " ": ("000", "000", "000", "000", "000"),
}


def text(canvas: Raster, x: int, y: int, value: str, color=INK, scale: int = 3) -> None:
    cursor = x
    for character in value.upper():
        glyph = FONT.get(character, FONT[" "])
        for row, bits in enumerate(glyph):
            for column, bit in enumerate(bits):
                if bit == "1":
                    for dy in range(scale):
                        for dx in range(scale):
                            canvas.point(cursor + column * scale + dx, y + row * scale + dy, color, 0)
        cursor += (len(glyph[0]) + 1) * scale


def arrow(canvas: Raster, start: tuple[int, int], end: tuple[int, int], color=BLUE, width: int = 3) -> None:
    canvas.line(*start, *end, color, width)
    angle = math.atan2(end[1] - start[1], end[0] - start[0])
    length = 18
    for offset in (math.pi * 0.82, -math.pi * 0.82):
        tip = (
            end[0] + length * math.cos(angle + offset),
            end[1] + length * math.sin(angle + offset),
        )
        canvas.line(*end, *tip, color, width)


def point(canvas: Raster, position: tuple[int, int], color, label: str, offset=(8, -25)) -> None:
    canvas.point(*position, color, 5)
    text(canvas, position[0] + offset[0], position[1] + offset[1], label, color, 4)


def grid(canvas: Raster, origin=(120, 390), step=55, columns=11, rows=7) -> None:
    ox, oy = origin
    for index in range(columns + 1):
        x = ox + index * step
        canvas.line(x, oy - rows * step, x, oy, GRID)
    for index in range(rows + 1):
        y = oy - index * step
        canvas.line(ox, y, ox + columns * step, y, GRID)
    arrow(canvas, (ox, oy), (ox + columns * step + 25, oy), INK, 2)
    arrow(canvas, (ox, oy), (ox, oy - rows * step - 25), INK, 2)
    text(canvas, ox + columns * step + 5, oy + 12, "X", INK, 3)
    text(canvas, ox - 28, oy - rows * step - 28, "Y", INK, 3)


def vector_pythagoras() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    grid(canvas)
    a = (230, 335)
    b = (560, 170)
    c = (560, 335)
    point(canvas, a, BLUE, "A", (-12, -38))
    point(canvas, b, RED, "B", (15, -20))
    arrow(canvas, a, b, PURPLE, 4)
    canvas.line(*a, *c, GREEN, 3)
    canvas.line(*c, *b, ORANGE, 3)
    point(canvas, c, INK, "C", (15, 10))
    text(canvas, 350, 350, "DX", GREEN, 3)
    text(canvas, 575, 250, "DY", ORANGE, 3)
    text(canvas, 365, 220, "D", PURPLE, 4)
    text(canvas, 255, 430, "D^2=DX^2+DY^2", INK, 3)
    return canvas


def trig_triangle() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    a, b, c = (150, 380), (650, 380), (650, 130)
    canvas.line(*a, *b, BLUE, 4)
    canvas.line(*b, *c, RED, 4)
    canvas.line(*a, *c, PURPLE, 4)
    point(canvas, a, BLUE, "A", (-8, -35))
    point(canvas, b, RED, "B", (12, 8))
    point(canvas, c, PURPLE, "C", (12, -28))
    canvas.line(620, 380, 620, 350, INK, 2)
    canvas.line(620, 350, 650, 350, INK, 2)
    text(canvas, 335, 395, "ADJACENT", BLUE, 3)
    text(canvas, 665, 245, "OPP", RED, 3)
    text(canvas, 380, 230, "HYP", PURPLE, 3)
    # Arc d'angle en A.
    previous = None
    for degree in range(0, 28):
        angle = math.radians(degree)
        current = (a[0] + 70 * math.cos(angle), a[1] - 70 * math.sin(angle))
        if previous:
            canvas.line(*previous, *current, ORANGE, 2)
        previous = current
    text(canvas, 215, 345, "THETA", ORANGE, 2)
    text(canvas, 155, 445, "COS THETA=ADJ/HYP", INK, 2)
    text(canvas, 455, 445, "SIN THETA=OPP/HYP", INK, 2)
    return canvas


def equivalent_angles() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (400, 250)
    radius = 150
    # Cercle.
    previous = None
    for degree in range(361):
        angle = math.radians(degree)
        current = (center[0] + radius * math.cos(angle), center[1] - radius * math.sin(angle))
        if previous:
            canvas.line(*previous, *current, BLUE, 2)
        previous = current
    arrow(canvas, (170, center[1]), (640, center[1]), INK, 2)
    arrow(canvas, (center[0], 430), (center[0], 65), INK, 2)
    angle = math.radians(40)
    endpoint = (
        center[0] + radius * math.cos(angle),
        center[1] - radius * math.sin(angle),
    )
    arrow(canvas, center, (round(endpoint[0]), round(endpoint[1])), RED, 4)
    point(canvas, center, INK, "O", (-35, 12))
    point(canvas, (round(endpoint[0]), round(endpoint[1])), RED, "A", (15, -30))
    text(canvas, 460, 185, "THETA", ORANGE, 3)
    text(canvas, 490, 340, "THETA+360", PURPLE, 3)
    text(canvas, 215, 440, "THETA EQUIV THETA+360", INK, 3)
    return canvas


def area_under_curve() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    ox, oy = 100, 400
    arrow(canvas, (ox, oy), (735, oy), INK, 2)
    arrow(canvas, (ox, oy), (ox, 65), INK, 2)
    points: list[tuple[float, float]] = []
    for index in range(500):
        x = index / 499 * 3
        px = ox + x / 3 * 580
        py = oy - (0.55 * x * x + 0.4) / 5.5 * 300
        points.append((px, py))
        canvas.line(px, py, px, oy, rgb("#bfdbfe"))
    for left, right in zip(points, points[1:]):
        canvas.line(*left, *right, BLUE, 3)
    text(canvas, 365, 300, "AIRE", RED, 4)
    text(canvas, 680, 412, "X", INK, 3)
    text(canvas, 72, 60, "Y", INK, 3)
    text(canvas, 220, 445, "AIRE=SOMME DES BANDES", INK, 3)
    return canvas


def complex_plane() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (390, 260)
    arrow(canvas, (80, center[1]), (730, center[1]), INK, 2)
    arrow(canvas, (center[0], 430), (center[0], 65), INK, 2)
    endpoint = (590, 135)
    arrow(canvas, center, endpoint, PURPLE, 4)
    canvas.line(endpoint[0], endpoint[1], endpoint[0], center[1], RED, 2)
    canvas.line(center[0], center[1], endpoint[0], center[1], GREEN, 2)
    point(canvas, endpoint, PURPLE, "Z", (15, -28))
    text(canvas, 485, 275, "A", GREEN, 4)
    text(canvas, 605, 195, "B", RED, 4)
    text(canvas, 480, 185, "R", PURPLE, 4)
    text(canvas, 705, 275, "RE", INK, 3)
    text(canvas, 350, 70, "IM", INK, 3)
    text(canvas, 250, 440, "R^2=A^2+B^2", INK, 3)
    return canvas


def sphere_geodesic() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (390, 235)
    radius = 165
    # Contour de la sphère.
    previous = None
    for degree in range(361):
        angle = math.radians(degree)
        current = (center[0] + radius * math.cos(angle), center[1] - radius * math.sin(angle))
        if previous:
            canvas.line(*previous, *current, BLUE, 3)
        previous = current
    # Équateur et méridiens projetés.
    previous = None
    for degree in range(361):
        angle = math.radians(degree)
        current = (center[0] + radius * math.cos(angle), center[1] + 45 * math.sin(angle))
        if previous:
            canvas.line(*previous, *current, GRID, 2)
        previous = current
    for compression in (0.35, 0.7):
        previous = None
        for degree in range(361):
            angle = math.radians(degree)
            current = (
                center[0] + radius * compression * math.cos(angle),
                center[1] - radius * math.sin(angle),
            )
            if previous:
                canvas.line(*previous, *current, GRID, 1)
            previous = current
    a = (285, 330)
    b = (500, 125)
    point(canvas, a, RED, "A", (-48, 12))
    point(canvas, b, RED, "B", (18, -30))
    # Arc de grand cercle : chemin géodésique.
    geo: list[tuple[float, float]] = []
    for index in range(101):
        t = index / 100
        x = a[0] + (b[0] - a[0]) * t
        y = a[1] + (b[1] - a[1]) * t - 75 * math.sin(math.pi * t)
        geo.append((x, y))
    for left, right in zip(geo, geo[1:]):
        canvas.line(*left, *right, GREEN, 4)
    # Chemin plus long.
    other: list[tuple[float, float]] = []
    for index in range(101):
        t = index / 100
        x = a[0] + (b[0] - a[0]) * t + 90 * math.sin(math.pi * t)
        y = a[1] + (b[1] - a[1]) * t + 45 * math.sin(2 * math.pi * t)
        other.append((x, y))
    for index, (left, right) in enumerate(zip(other, other[1:])):
        if index % 6 < 3:
            canvas.line(*left, *right, ORANGE, 3)
    text(canvas, 75, 420, "VERT=GEODESIQUE", GREEN, 3)
    text(canvas, 430, 420, "ORANGE=AUTRE CHEMIN", ORANGE, 2)
    text(canvas, 95, 95, "GRAND CERCLE", GREEN, 2)
    text(canvas, 190, 452, "GEODESIQUE=CHEMIN LOCALEMENT LE PLUS DROIT", INK, 2)
    return canvas


def circle(
    canvas: Raster,
    center: tuple[int, int],
    radius: int,
    color=INK,
    width: int = 2,
) -> None:
    previous = None
    for degree in range(361):
        angle = math.radians(degree)
        current = (
            center[0] + radius * math.cos(angle),
            center[1] - radius * math.sin(angle),
        )
        if previous:
            canvas.line(*previous, *current, color, width)
        previous = current


def ellipse(
    canvas: Raster,
    center: tuple[int, int],
    radius_x: int,
    radius_y: int,
    color=INK,
    width: int = 2,
) -> None:
    previous = None
    for degree in range(361):
        angle = math.radians(degree)
        current = (
            center[0] + radius_x * math.cos(angle),
            center[1] - radius_y * math.sin(angle),
        )
        if previous:
            canvas.line(*previous, *current, color, width)
        previous = current


def free_body_diagram() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Sol.
    canvas.line(95, 365, 705, 365, INK, 3)
    for x in range(100, 700, 28):
        canvas.line(x, 365, x - 18, 385, GRID, 2)
    # Bloc.
    for left, right in (
        ((320, 250), (480, 250)),
        ((480, 250), (480, 365)),
        ((480, 365), (320, 365)),
        ((320, 365), (320, 250)),
    ):
        canvas.line(*left, *right, BLUE, 4)
    center = (400, 307)
    arrow(canvas, center, (400, 145), GREEN, 4)
    arrow(canvas, center, (400, 445), RED, 4)
    arrow(canvas, center, (625, 307), PURPLE, 4)
    arrow(canvas, center, (210, 307), ORANGE, 4)
    text(canvas, 420, 150, "N", GREEN, 5)
    text(canvas, 420, 420, "P=MG", RED, 3)
    text(canvas, 605, 275, "F", PURPLE, 5)
    text(canvas, 100, 275, "FROTTEMENT", ORANGE, 2)
    text(canvas, 255, 65, "SOMME F = M A", INK, 4)
    return canvas


def wave_anatomy() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    axis_y = 270
    arrow(canvas, (70, axis_y), (735, axis_y), INK, 2)
    arrow(canvas, (90, 420), (90, 65), INK, 2)
    points = []
    for index in range(900):
        x = 90 + index / 899 * 620
        phase = (x - 90) / 155 * 2 * math.pi
        y = axis_y - 105 * math.sin(phase)
        points.append((x, y))
    for left, right in zip(points, points[1:]):
        canvas.line(*left, *right, BLUE, 3)
    # Amplitude.
    arrow(canvas, (245, axis_y), (245, axis_y - 105), RED, 3)
    text(canvas, 260, 190, "AMPLITUDE A", RED, 3)
    # Longueur d'onde entre deux crêtes.
    x1, x2, top = 129, 284, 120
    canvas.line(x1, top, x2, top, GREEN, 3)
    canvas.line(x1, top - 10, x1, top + 10, GREEN, 3)
    canvas.line(x2, top - 10, x2, top + 10, GREEN, 3)
    text(canvas, 165, 85, "LAMBDA", GREEN, 3)
    text(canvas, 465, 410, "V = LAMBDA X FREQUENCE", INK, 2)
    return canvas


def electromagnetic_fields() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Propagation.
    arrow(canvas, (105, 320), (710, 320), INK, 3)
    text(canvas, 575, 345, "PROPAGATION", INK, 2)
    origin = (250, 320)
    arrow(canvas, origin, (250, 95), RED, 4)
    arrow(canvas, origin, (455, 410), BLUE, 4)
    text(canvas, 265, 105, "CHAMP E", RED, 3)
    text(canvas, 430, 425, "CHAMP B", BLUE, 3)
    text(canvas, 145, 60, "E PERP B PERP PROPAGATION", INK, 3)
    # Onde stylisée.
    previous_e = previous_b = None
    for index in range(500):
        x = 260 + index / 499 * 390
        phase = index / 499 * 4 * math.pi
        current_e = (x, 245 - 65 * math.sin(phase))
        current_b = (x, 345 + 45 * math.sin(phase))
        if previous_e:
            canvas.line(*previous_e, *current_e, RED, 2)
            canvas.line(*previous_b, *current_b, BLUE, 2)
        previous_e, previous_b = current_e, current_b
    return canvas


def light_clock() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Horloge au repos.
    canvas.line(120, 120, 300, 120, BLUE, 4)
    canvas.line(120, 390, 300, 390, BLUE, 4)
    arrow(canvas, (210, 365), (210, 145), RED, 3)
    text(canvas, 125, 80, "HORLOGE AU REPOS", INK, 3)
    text(canvas, 145, 420, "TRAJET = 2H", RED, 3)
    # Horloge en mouvement, trajet diagonal.
    canvas.line(450, 120, 630, 120, BLUE, 4)
    canvas.line(520, 390, 700, 390, BLUE, 4)
    arrow(canvas, (610, 365), (540, 145), PURPLE, 3)
    arrow(canvas, (540, 145), (680, 365), PURPLE, 3)
    arrow(canvas, (475, 440), (685, 440), GREEN, 3)
    text(canvas, 455, 80, "HORLOGE EN MOUVEMENT", INK, 3)
    text(canvas, 515, 455, "VITESSE V", GREEN, 3)
    text(canvas, 365, 35, "TRAJET LUMINEUX PLUS LONG => DELTA T PLUS GRAND", INK, 2)
    return canvas


def michelson_interferometer() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (100, 300)
    splitter = (360, 300)
    mirror_h = (650, 300)
    mirror_v = (360, 90)
    detector = (360, 430)
    arrow(canvas, source, splitter, RED, 3)
    arrow(canvas, splitter, mirror_h, BLUE, 3)
    arrow(canvas, splitter, mirror_v, GREEN, 3)
    arrow(canvas, splitter, detector, PURPLE, 3)
    canvas.line(335, 275, 385, 325, INK, 4)
    canvas.line(650, 250, 650, 350, INK, 5)
    canvas.line(310, 90, 410, 90, INK, 5)
    point(canvas, source, RED, "SOURCE", (-20, 25))
    text(canvas, 285, 330, "SEPARATEUR", INK, 2)
    text(canvas, 610, 230, "MIROIR", BLUE, 2)
    text(canvas, 390, 70, "MIROIR", GREEN, 2)
    text(canvas, 385, 420, "DETECTEUR", PURPLE, 2)
    text(canvas, 180, 55, "DEUX TRAJETS RECOMBINES => INTERFERENCES", INK, 2)
    return canvas


def orbit_gravity() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    sun = (400, 245)
    ellipse(canvas, sun, 270, 135, GRID, 2)
    circle(canvas, sun, 58, ORANGE, 4)
    text(canvas, 365, 235, "MASSE M", ORANGE, 2)
    planet = (655, 200)
    circle(canvas, planet, 16, BLUE, 4)
    text(canvas, 675, 175, "PLANETE", BLUE, 2)
    arrow(canvas, planet, (570, 215), RED, 4)
    arrow(canvas, planet, (665, 105), GREEN, 4)
    text(canvas, 545, 230, "FORCE", RED, 3)
    text(canvas, 680, 105, "VITESSE", GREEN, 3)
    canvas.line(*sun, *planet, PURPLE, 2)
    text(canvas, 515, 185, "R", PURPLE, 4)
    text(canvas, 220, 430, "F = G M M / R^2", INK, 3)
    return canvas


def black_hole_regions() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (400, 245)
    circle(canvas, center, 55, INK, 5)
    circle(canvas, center, 125, RED, 4)
    circle(canvas, center, 205, BLUE, 2)
    text(canvas, 315, 145, "SINGULARITE", INK, 2)
    arrow(canvas, (385, 165), center, INK, 2)
    text(canvas, 510, 145, "HORIZON R=RS", RED, 3)
    text(canvas, 590, 65, "ESPACE EXTERIEUR", BLUE, 2)
    arrow(canvas, (650, 245), (560, 245), GREEN, 3)
    text(canvas, 605, 210, "LUMIERE", GREEN, 2)
    arrow(canvas, (500, 300), (445, 275), ORANGE, 3)
    text(canvas, 500, 325, "AUCUN RETOUR", ORANGE, 2)
    text(canvas, 245, 455, "RS = 2 G M / C^2", INK, 3)
    return canvas


def cosmic_expansion() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Trois instants avec galaxies qui s'éloignent.
    centers = (155, 400, 650)
    radii = (55, 90, 125)
    for index, (cx, radius) in enumerate(zip(centers, radii), start=1):
        circle(canvas, (cx, 245), radius, GRID, 2)
        for degree in (20, 110, 200, 290):
            angle = math.radians(degree)
            p = (round(cx + radius * math.cos(angle)), round(245 - radius * math.sin(angle)))
            circle(canvas, p, 7, BLUE, 3)
        text(canvas, cx - 25, 405, f"T{index}", INK, 3)
    arrow(canvas, (225, 245), (315, 245), GREEN, 3)
    arrow(canvas, (495, 245), (535, 245), GREEN, 3)
    text(canvas, 225, 70, "LES DISTANCES AUGMENTENT AVEC A(T)", INK, 3)
    text(canvas, 190, 445, "LES GALAXIES NE GROSSISSENT PAS", RED, 2)
    return canvas


def gravitational_wave_ring() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    centers = ((210, 235), (590, 235))
    labels = ("POLARISATION PLUS", "POLARISATION CROIX")
    for center, label in zip(centers, labels):
        circle(canvas, center, 115, GRID, 2)
        for degree in range(0, 360, 45):
            angle = math.radians(degree)
            p = (round(center[0] + 105 * math.cos(angle)), round(center[1] - 70 * math.sin(angle)))
            circle(canvas, p, 6, BLUE, 3)
        text(canvas, center[0] - 90, 390, label, INK, 2)
    arrow(canvas, (210, 235), (210, 100), RED, 3)
    arrow(canvas, (210, 235), (335, 235), RED, 3)
    arrow(canvas, (590, 235), (680, 145), PURPLE, 3)
    arrow(canvas, (590, 235), (680, 325), PURPLE, 3)
    text(canvas, 180, 55, "L ONDE ETIRE ET COMPRIME LES DISTANCES", INK, 3)
    return canvas


def photoelectric_effect() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Plaque métallique.
    canvas.line(470, 95, 470, 400, INK, 8)
    text(canvas, 485, 365, "METAL", INK, 3)
    # Photons.
    for offset in (0, 55, 110):
        arrow(canvas, (90, 135 + offset), (440, 175 + offset), PURPLE, 3)
    text(canvas, 95, 85, "PHOTONS E=H NU", PURPLE, 3)
    # Électrons émis.
    arrow(canvas, (480, 175), (690, 105), BLUE, 3)
    arrow(canvas, (480, 260), (700, 260), BLUE, 3)
    arrow(canvas, (480, 335), (675, 410), BLUE, 3)
    text(canvas, 565, 230, "ELECTRONS", BLUE, 3)
    text(canvas, 115, 445, "ENERGIE CINETIQUE = H NU - TRAVAIL D EXTRACTION", INK, 2)
    return canvas


def potential_barrier() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    ox, oy = 90, 390
    arrow(canvas, (ox, oy), (735, oy), INK, 2)
    arrow(canvas, (ox, oy), (ox, 65), INK, 2)
    # Barrière.
    canvas.line(360, oy, 360, 135, RED, 4)
    canvas.line(360, 135, 520, 135, RED, 4)
    canvas.line(520, 135, 520, oy, RED, 4)
    text(canvas, 400, 105, "V0", RED, 4)
    text(canvas, 410, 420, "LARGEUR A", RED, 3)
    # Niveau d'énergie.
    canvas.line(120, 245, 700, 245, GREEN, 3)
    text(canvas, 650, 220, "ENERGIE E", GREEN, 3)
    # Onde avant, décroissance, après.
    previous = None
    for px in range(115, 360):
        y = 300 - 35 * math.sin((px - 115) / 18)
        if previous:
            canvas.line(*previous, px, y, BLUE, 2)
        previous = (px, y)
    previous = None
    for px in range(360, 520):
        y = 300 - 35 * math.exp(-(px - 360) / 45)
        if previous:
            canvas.line(*previous, px, y, ORANGE, 2)
        previous = (px, y)
    previous = None
    for px in range(520, 700):
        y = 300 - 8 * math.sin((px - 520) / 18)
        if previous:
            canvas.line(*previous, px, y, BLUE, 2)
        previous = (px, y)
    text(canvas, 120, 345, "ONDE INCIDENTE", BLUE, 2)
    text(canvas, 540, 345, "ONDE TRANSMISE", BLUE, 2)
    text(canvas, 255, 60, "E < V0 MAIS TRANSMISSION NON NULLE", INK, 3)
    return canvas


def stern_gerlach() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (85, 245)
    magnet_x = 360
    detector_x = 710
    arrow(canvas, source, (325, 245), BLUE, 3)
    text(canvas, 70, 200, "SOURCE", BLUE, 3)
    # Aimant.
    canvas.line(magnet_x, 100, magnet_x + 100, 100, RED, 8)
    canvas.line(magnet_x, 390, magnet_x + 100, 390, RED, 8)
    text(canvas, 395, 125, "N", RED, 5)
    text(canvas, 395, 350, "S", RED, 5)
    # Séparation.
    arrow(canvas, (460, 245), (detector_x, 140), GREEN, 3)
    arrow(canvas, (460, 245), (detector_x, 350), PURPLE, 3)
    canvas.line(detector_x, 80, detector_x, 410, INK, 5)
    circle(canvas, (detector_x, 140), 10, GREEN, 3)
    circle(canvas, (detector_x, 350), 10, PURPLE, 3)
    text(canvas, 625, 105, "SPIN +", GREEN, 3)
    text(canvas, 625, 370, "SPIN -", PURPLE, 3)
    text(canvas, 210, 445, "DEUX IMPACTS DISCRETS PAS UNE BANDE CONTINUE", INK, 2)
    return canvas


def bloch_sphere() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (390, 245)
    radius = 165
    circle(canvas, center, radius, BLUE, 3)
    ellipse(canvas, center, radius, 45, GRID, 2)
    arrow(canvas, (center[0], 430), (center[0], 60), INK, 2)
    arrow(canvas, (145, center[1]), (645, center[1]), INK, 2)
    arrow(canvas, center, (510, 130), RED, 4)
    text(canvas, 520, 110, "ETAT PSI", RED, 3)
    text(canvas, 410, 65, "0", GREEN, 4)
    text(canvas, 410, 410, "1", PURPLE, 4)
    text(canvas, 560, 265, "X", INK, 3)
    text(canvas, 360, 235, "THETA", ORANGE, 2)
    text(canvas, 155, 450, "P(0)=COS^2(THETA/2)  P(1)=SIN^2(THETA/2)", INK, 2)
    return canvas


def entangled_pair() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (400, 235)
    circle(canvas, source, 28, ORANGE, 4)
    text(canvas, 350, 185, "SOURCE DE PAIRE", ORANGE, 2)
    left = (115, 235)
    right = (685, 235)
    arrow(canvas, source, left, BLUE, 3)
    arrow(canvas, source, right, PURPLE, 3)
    canvas.line(left[0], 120, left[0], 350, INK, 5)
    canvas.line(right[0], 120, right[0], 350, INK, 5)
    text(canvas, 55, 95, "MESURE A", BLUE, 3)
    text(canvas, 625, 95, "MESURE B", PURPLE, 3)
    circle(canvas, (left[0], 180), 10, BLUE, 3)
    circle(canvas, (left[0], 290), 10, BLUE, 3)
    circle(canvas, (right[0], 180), 10, PURPLE, 3)
    circle(canvas, (right[0], 290), 10, PURPLE, 3)
    text(canvas, 55, 390, "RESULTAT ALEATOIRE", BLUE, 2)
    text(canvas, 600, 390, "RESULTAT ALEATOIRE", PURPLE, 2)
    text(canvas, 205, 445, "LES RESULTATS PRESENTENT DES CORRELATIONS", INK, 3)
    return canvas


def double_slit_experiment() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (85, 240)
    plate_x = 350
    screen_x = 710
    arrow(canvas, source, (plate_x - 20, 240), PURPLE, 3)
    text(canvas, 55, 190, "SOURCE", PURPLE, 3)
    # Plaque opaque et fentes.
    canvas.line(plate_x, 75, plate_x, 195, INK, 7)
    canvas.line(plate_x, 220, plate_x, 260, INK, 7)
    canvas.line(plate_x, 285, plate_x, 405, INK, 7)
    text(canvas, 300, 430, "DEUX FENTES", INK, 2)
    # Rayons vers écran.
    for slit_y in (207, 273):
        for target_y in range(110, 381, 45):
            canvas.line(plate_x + 4, slit_y, screen_x, target_y, GRID, 1)
    canvas.line(screen_x, 75, screen_x, 405, INK, 6)
    # Franges.
    for index, y in enumerate(range(100, 391, 25)):
        color = BLUE if index % 2 == 0 else rgb("#bfdbfe")
        width = 12 if index % 2 == 0 else 4
        canvas.line(screen_x + 10, y, screen_x + 45, y, color, width)
    text(canvas, 625, 430, "ECRAN", INK, 3)
    text(canvas, 430, 55, "INTERFERENCES CLAIRES ET SOMBRES", BLUE, 2)
    text(canvas, 165, 455, "DEUX CHEMINS COHERENTS => FIGURE D INTERFERENCE", INK, 2)
    return canvas


def rutherford_scattering() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (80, 240)
    foil_x = 405
    arrow(canvas, source, (foil_x - 15, 240), BLUE, 3)
    text(canvas, 60, 185, "SOURCE ALPHA", BLUE, 2)
    canvas.line(foil_x, 80, foil_x, 400, ORANGE, 8)
    text(canvas, 345, 420, "FEUILLE D OR", ORANGE, 2)
    nucleus = (405, 240)
    circle(canvas, nucleus, 12, RED, 4)
    text(canvas, 420, 205, "NOYAU", RED, 2)
    # Majorité presque droite.
    for offset in (-60, -30, 0, 30, 60):
        canvas.line(foil_x + 10, 240 + offset, 710, 240 + offset + offset // 6, GREEN, 2)
    # Quelques grandes déviations.
    arrow(canvas, (foil_x + 5, 225), (630, 85), PURPLE, 3)
    arrow(canvas, (foil_x + 5, 255), (260, 385), RED, 3)
    text(canvas, 500, 65, "RARES GRANDES DEVIATIONS", PURPLE, 2)
    text(canvas, 95, 450, "LA MAJEURE PARTIE DE L ATOME EST VIDE", INK, 3)
    return canvas


def franck_hertz_experiment() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Tube et électrodes.
    canvas.line(90, 100, 710, 100, BLUE, 3)
    canvas.line(710, 100, 710, 370, BLUE, 3)
    canvas.line(710, 370, 90, 370, BLUE, 3)
    canvas.line(90, 370, 90, 100, BLUE, 3)
    canvas.line(165, 135, 165, 335, RED, 6)
    canvas.line(500, 135, 500, 335, GREEN, 6)
    canvas.line(620, 135, 620, 335, PURPLE, 6)
    text(canvas, 110, 75, "CATHODE", RED, 2)
    text(canvas, 455, 75, "GRILLE", GREEN, 2)
    text(canvas, 585, 75, "ANODE", PURPLE, 2)
    arrow(canvas, (180, 235), (485, 235), ORANGE, 3)
    text(canvas, 245, 200, "ELECTRONS ACCELERES", ORANGE, 2)
    # Atomes de mercure.
    for position in ((300, 150), (365, 285), (430, 175), (265, 310)):
        circle(canvas, position, 12, INK, 2)
        text(canvas, position[0] - 10, position[1] - 6, "HG", INK, 2)
    arrow(canvas, (330, 235), (330, 150), RED, 2)
    text(canvas, 335, 135, "PERTE 4.9 EV", RED, 2)
    text(canvas, 135, 425, "COURANT: MAXIMA SEPARES PAR ENVIRON 4.9 V", INK, 3)
    return canvas


def electron_diffraction() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (85, 240)
    crystal = (390, 240)
    arrow(canvas, source, (350, 240), BLUE, 3)
    text(canvas, 55, 190, "ELECTRONS", BLUE, 3)
    # Cristal de nickel.
    for row in range(5):
        for column in range(5):
            point_pos = (crystal[0] + column * 25, crystal[1] - 50 + row * 25)
            circle(canvas, point_pos, 5, ORANGE, 2)
    text(canvas, 360, 330, "CRISTAL NI", ORANGE, 2)
    # Faisceaux diffractés.
    for angle, color in ((-35, GREEN), (-18, PURPLE), (18, PURPLE), (35, GREEN)):
        rad = math.radians(angle)
        endpoint = (710, round(240 + 320 * math.tan(rad)))
        arrow(canvas, (515, 240), endpoint, color, 3)
    canvas.line(725, 65, 725, 415, INK, 5)
    text(canvas, 615, 445, "DETECTEUR ANGULAIRE", INK, 2)
    text(canvas, 190, 55, "PICS DE DIFFRACTION => LAMBDA = H/P", INK, 3)
    return canvas


def eclipse_deflection() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    star = (80, 135)
    sun = (400, 240)
    earth = (720, 310)
    circle(canvas, star, 10, BLUE, 3)
    text(canvas, 45, 90, "ETOILE", BLUE, 3)
    circle(canvas, sun, 75, ORANGE, 5)
    text(canvas, 365, 230, "SOLEIL", ORANGE, 2)
    circle(canvas, earth, 22, GREEN, 4)
    text(canvas, 680, 350, "TERRE", GREEN, 3)
    # Position apparente droite.
    canvas.line(*star, *earth, GRID, 2)
    # Rayon courbé.
    path = []
    for index in range(101):
        t = index / 100
        x = star[0] + (earth[0] - star[0]) * t
        y = star[1] + (earth[1] - star[1]) * t - 95 * math.sin(math.pi * t)
        path.append((x, y))
    for left, right in zip(path, path[1:]):
        canvas.line(*left, *right, RED, 3)
    text(canvas, 420, 85, "LUMIERE DEVIEE", RED, 3)
    text(canvas, 120, 430, "L ECLIPSE MASQUE LE SOLEIL ET REND LES ETOILES VISIBLES", INK, 2)
    return canvas


def pound_rebka_experiment() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    tower_x = 395
    canvas.line(280, 65, 510, 65, INK, 5)
    canvas.line(280, 415, 510, 415, INK, 5)
    canvas.line(280, 65, 280, 415, GRID, 3)
    canvas.line(510, 65, 510, 415, GRID, 3)
    source = (tower_x, 370)
    absorber = (tower_x, 110)
    circle(canvas, source, 18, RED, 4)
    circle(canvas, absorber, 18, BLUE, 4)
    arrow(canvas, source, absorber, PURPLE, 3)
    text(canvas, 425, 350, "SOURCE GAMMA", RED, 2)
    text(canvas, 425, 95, "ABSORBEUR", BLUE, 2)
    text(canvas, 75, 230, "HAUTEUR 22.5 M", INK, 3)
    text(canvas, 535, 175, "DECALAGE", PURPLE, 3)
    text(canvas, 535, 210, "GRAVITATIONNEL", PURPLE, 2)
    text(canvas, 150, 455, "DELTA NU / NU = DELTA PHI / C^2", INK, 3)
    return canvas


def bell_test_apparatus() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    source = (400, 240)
    circle(canvas, source, 24, ORANGE, 4)
    text(canvas, 345, 190, "PAIRE INTRIQUEE", ORANGE, 2)
    left_polarizer = (210, 240)
    right_polarizer = (590, 240)
    arrow(canvas, source, left_polarizer, BLUE, 3)
    arrow(canvas, source, right_polarizer, PURPLE, 3)
    canvas.line(180, 180, 240, 300, BLUE, 6)
    canvas.line(560, 300, 620, 180, PURPLE, 6)
    text(canvas, 145, 155, "POLARISEUR A", BLUE, 2)
    text(canvas, 555, 155, "POLARISEUR B", PURPLE, 2)
    arrow(canvas, (190, 320), (100, 390), BLUE, 3)
    arrow(canvas, (610, 320), (700, 390), PURPLE, 3)
    text(canvas, 45, 420, "DETECTEUR A", BLUE, 2)
    text(canvas, 630, 420, "DETECTEUR B", PURPLE, 2)
    text(canvas, 145, 55, "COMPARAISON DES COINCIDENCES POUR PLUSIEURS ANGLES", INK, 2)
    return canvas


def ligo_interferometer() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    splitter = (280, 300)
    mirror_x = (700, 300)
    mirror_y = (280, 80)
    laser = (70, 300)
    detector = (280, 420)
    arrow(canvas, laser, splitter, RED, 3)
    arrow(canvas, splitter, mirror_x, BLUE, 3)
    arrow(canvas, splitter, mirror_y, GREEN, 3)
    arrow(canvas, splitter, detector, PURPLE, 3)
    canvas.line(255, 275, 305, 325, INK, 5)
    canvas.line(mirror_x[0], 250, mirror_x[0], 350, INK, 6)
    canvas.line(230, mirror_y[1], 330, mirror_y[1], INK, 6)
    text(canvas, 55, 250, "LASER", RED, 3)
    text(canvas, 520, 330, "BRAS 4 KM", BLUE, 3)
    text(canvas, 300, 135, "BRAS 4 KM", GREEN, 3)
    text(canvas, 310, 410, "DETECTEUR", PURPLE, 2)
    text(canvas, 105, 50, "UNE ONDE GRAVITATIONNELLE MODIFIE LES LONGUEURS DES BRAS", INK, 2)
    return canvas


def eratosthenes_shadows() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Terre simplifiée.
    center = (400, 420)
    radius = 330
    previous = None
    for degree in range(38, 143):
        angle = math.radians(degree)
        current = (center[0] + radius * math.cos(angle), center[1] - radius * math.sin(angle))
        if previous:
            canvas.line(*previous, *current, BLUE, 4)
        previous = current
    alex = (300, 115)
    syene = (500, 115)
    point(canvas, alex, RED, "A", (-18, 12))
    point(canvas, syene, GREEN, "S", (12, 12))
    text(canvas, 105, 55, "ALEXANDRIE", RED, 3)
    text(canvas, 530, 55, "SYENE", GREEN, 3)
    canvas.line(alex[0], alex[1], alex[0], alex[1] - 120, RED, 5)
    canvas.line(syene[0], syene[1], syene[0], syene[1] - 120, GREEN, 5)
    # Rayons solaires parallèles.
    for x in (220, 300, 380, 500, 580):
        arrow(canvas, (x - 90, 15), (x, 105), ORANGE, 2)
    # Ombre à Alexandrie.
    canvas.line(alex[0], alex[1], alex[0] + 55, alex[1], INK, 4)
    text(canvas, 320, 135, "OMBRE", INK, 2)
    text(canvas, 475, 135, "PAS D OMBRE", GREEN, 2)
    text(canvas, 230, 215, "ANGLE ENVIRON 7.2 DEGRES = 1/50 TOUR", RED, 2)
    text(canvas, 185, 455, "CIRCONFERENCE ENVIRON 50 X DISTANCE ENTRE LES VILLES", INK, 2)
    return canvas


def cavendish_balance() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    center = (400, 235)
    # Fil de torsion.
    canvas.line(center[0], 50, center[0], center[1], INK, 3)
    text(canvas, 420, 70, "FIL DE TORSION", INK, 2)
    # Barre.
    canvas.line(190, 280, 610, 190, BLUE, 5)
    small_left = (205, 277)
    small_right = (595, 193)
    circle(canvas, small_left, 18, BLUE, 4)
    circle(canvas, small_right, 18, BLUE, 4)
    large_left = (170, 190)
    large_right = (630, 280)
    circle(canvas, large_left, 48, RED, 4)
    circle(canvas, large_right, 48, RED, 4)
    arrow(canvas, small_left, large_left, GREEN, 3)
    arrow(canvas, small_right, large_right, GREEN, 3)
    text(canvas, 85, 125, "GRANDE MASSE", RED, 2)
    text(canvas, 600, 350, "GRANDE MASSE", RED, 2)
    text(canvas, 285, 330, "ATTRACTION => ROTATION", GREEN, 3)
    text(canvas, 170, 445, "ANGLE DE TORSION => FORCE GRAVITATIONNELLE", INK, 3)
    return canvas


def flying_atomic_clocks() -> Raster:
    canvas = Raster(WIDTH, HEIGHT)
    # Terre.
    circle(canvas, (400, 260), 135, BLUE, 4)
    text(canvas, 355, 250, "TERRE", BLUE, 4)
    # Deux trajets.
    arrow(canvas, (260, 150), (540, 150), GREEN, 3)
    arrow(canvas, (540, 370), (260, 370), PURPLE, 3)
    text(canvas, 275, 105, "VOL VERS L EST", GREEN, 3)
    text(canvas, 275, 405, "VOL VERS L OUEST", PURPLE, 3)
    # Horloges.
    for position, color in (((245, 150), GREEN), ((555, 370), PURPLE), ((400, 260), RED)):
        circle(canvas, position, 24, color, 3)
        canvas.line(position[0], position[1], position[0], position[1] - 15, color, 2)
        canvas.line(position[0], position[1], position[0] + 12, position[1] + 8, color, 2)
    text(canvas, 310, 285, "HORLOGE DE REFERENCE", RED, 2)
    text(canvas, 130, 455, "COMPARAISON APRES LES TOURS DU MONDE: ECARTS EN NANOSECONDES", INK, 2)
    return canvas


@dataclass(frozen=True)
class Schema:
    filename: str
    courses: tuple[str, ...]
    title: str
    caption: str
    factory: callable


SCHEMAS = (
    Schema(
        "geometrie/vecteur_pythagore.png",
        (
            "relativite_restreinte/03_reperage_dans_le_plan.md",
            "relativite_restreinte/05_vecteurs.md",
            "relativite_generale/03_reperage_et_coordonnees.md",
            "relativite_generale/05_vecteurs.md",
            "mecanique_quantique/05_vecteurs.md",
        ),
        "Vecteur AB et décomposition selon les axes",
        "Le déplacement horizontal Δx et le déplacement vertical Δy forment un triangle rectangle. "
        "La longueur du vecteur se calcule par Pythagore : |AB|=√(Δx²+Δy²).",
        vector_pythagoras,
    ),
    Schema(
        "geometrie/triangle_trigonometrie.png",
        (
            "relativite_restreinte/06_trigonometrie.md",
            "relativite_generale/06_trigonometrie_et_geometrie.md",
            "mecanique_quantique/06_trigonometrie.md",
        ),
        "Triangle rectangle et rapports trigonométriques",
        "Par rapport à l’angle θ placé en A : cos θ=adjacent/hypoténuse, "
        "sin θ=opposé/hypoténuse et tan θ=opposé/adjacent.",
        trig_triangle,
    ),
    Schema(
        "geometrie/angles_equivalents.png",
        (
            "relativite_restreinte/06_trigonometrie.md",
            "relativite_generale/06_trigonometrie_et_geometrie.md",
            "mecanique_quantique/06_trigonometrie.md",
        ),
        "Angles équivalents sur le cercle",
        "Les angles θ et θ+360° — ou θ+2π radians — aboutissent au même point du cercle : "
        "ils ont donc les mêmes sinus et cosinus.",
        equivalent_angles,
    ),
    Schema(
        "analyse/aire_sous_courbe.png",
        (
            "relativite_restreinte/12_calcul_differentiel_et_integral.md",
            "mecanique_quantique/08_derivees_et_integrales.md",
        ),
        "Aire sous une courbe et intégrale",
        "L’intégrale entre deux bornes additionne des bandes très fines. Pour une fonction positive, "
        "elle représente l’aire située entre la courbe et l’axe horizontal.",
        area_under_curve,
    ),
    Schema(
        "geometrie/plan_complexe.png",
        (
            "relativite_restreinte/14_nombres_complexes.md",
            "mecanique_quantique/07_nombres_complexes.md",
        ),
        "Nombre complexe dans le plan",
        "Le nombre z=a+ib est représenté par le point de coordonnées (a,b). Son module r est la "
        "distance à l’origine, obtenue par Pythagore : r=√(a²+b²).",
        complex_plane,
    ),
    Schema(
        "geometrie/geodesique_sphere.png",
        (
            "relativite_generale/18_geometrie_differentielle_bases.md",
            "relativite_generale/20_connexion_et_derivee_covariante.md",
            "relativite_generale/21_courbure.md",
            "relativite_generale/22_principe_dequivalence.md",
        ),
        "Géodésique entre deux points d’une sphère",
        "Sur une sphère, une géodésique suit un grand cercle. Elle généralise la ligne droite du plan : "
        "son vecteur tangent est transporté parallèlement le long du trajet.",
        sphere_geodesic,
    ),
    Schema(
        "physique/bilan_forces.png",
        (
            "relativite_restreinte/08_mecanique_classique_mouvement.md",
            "relativite_restreinte/15_mecanique_newtonienne.md",
            "relativite_generale/08_mecanique_classique.md",
            "mecanique_quantique/10_mecanique_classique.md",
        ),
        "Bilan des forces sur un bloc",
        "Chaque force est représentée par un vecteur appliqué au système. Leur somme vectorielle "
        "détermine l’accélération selon la relation ΣF=m a.",
        free_body_diagram,
    ),
    Schema(
        "physique/anatomie_onde.png",
        (
            "relativite_restreinte/10_ondes_et_lumiere.md",
            "relativite_generale/10_ondes_et_lumiere.md",
            "mecanique_quantique/11_ondes.md",
        ),
        "Amplitude et longueur d’onde",
        "L’amplitude mesure l’écart maximal à l’équilibre. La longueur d’onde λ est la distance "
        "entre deux points de même phase, par exemple deux crêtes successives.",
        wave_anatomy,
    ),
    Schema(
        "physique/champs_electromagnetiques.png",
        (
            "relativite_restreinte/16_electromagnetisme_classique.md",
            "relativite_restreinte/24_formulation_covariante_de_lelectromagnetisme.md",
        ),
        "Orientation des champs d’une onde électromagnétique",
        "Le champ électrique E, le champ magnétique B et la direction de propagation sont "
        "mutuellement perpendiculaires.",
        electromagnetic_fields,
    ),
    Schema(
        "physique/horloge_lumineuse.png",
        (
            "relativite_restreinte/11_temps_et_relativite_restreinte.md",
            "relativite_restreinte/19_dilatation_du_temps_et_contraction_des_longueurs.md",
            "relativite_generale/11_relativite_restreinte.md",
        ),
        "Horloge lumineuse et dilatation du temps",
        "Dans le référentiel où l’horloge se déplace, la lumière suit un trajet diagonal plus long. "
        "Comme sa vitesse reste c, la durée mesurée est plus grande.",
        light_clock,
    ),
    Schema(
        "physique/interferometre_michelson.png",
        ("relativite_restreinte/17_principe_de_relativite_et_experience_de_michelson_morley.md",),
        "Principe de l’interféromètre de Michelson",
        "Un séparateur envoie la lumière sur deux trajets perpendiculaires. Les faisceaux réfléchis "
        "se recombinent et produisent des interférences sensibles à une différence de durée.",
        michelson_interferometer,
    ),
    Schema(
        "physique/orbite_gravitation.png",
        (
            "relativite_generale/09_gravitation_newtonienne.md",
            "relativite_generale/24_solution_de_schwarzschild.md",
            "relativite_generale/25_tests_classiques_de_la_relativite_generale.md",
        ),
        "Vitesse tangentielle et force gravitationnelle",
        "La vitesse est tangentielle à l’orbite tandis que la gravitation pointe vers la masse "
        "centrale. Cette accélération centripète courbe continuellement la trajectoire.",
        orbit_gravity,
    ),
    Schema(
        "physique/regions_trou_noir.png",
        (
            "relativite_generale/24_solution_de_schwarzschild.md",
            "relativite_generale/26_trous_noirs.md",
        ),
        "Régions d’un trou noir de Schwarzschild",
        "L’horizon se situe au rayon rₛ=2GM/c². Une fois franchi vers l’intérieur, toutes les "
        "trajectoires futures restent dirigées vers la région centrale.",
        black_hole_regions,
    ),
    Schema(
        "physique/expansion_cosmique.png",
        ("relativite_generale/27_cosmologie_relativiste.md",),
        "Expansion de l’espace",
        "Lorsque le facteur d’échelle a(t) augmente, les distances entre galaxies non liées "
        "augmentent. Les galaxies elles-mêmes ne sont pas agrandies par ce schéma.",
        cosmic_expansion,
    ),
    Schema(
        "physique/polarisations_gravitationnelles.png",
        ("relativite_generale/28_ondes_gravitationnelles.md",),
        "Effet des polarisations gravitationnelles",
        "Une onde gravitationnelle déforme alternativement un anneau de particules. Les "
        "polarisations plus et croix diffèrent par une rotation de 45°.",
        gravitational_wave_ring,
    ),
    Schema(
        "physique/effet_photoelectrique.png",
        (
            "mecanique_quantique/12_lumiere_et_photons.md",
            "mecanique_quantique/20_physique_atomique_experimentale.md",
        ),
        "Effet photoélectrique",
        "Un photon transfère son énergie hν à un électron. L’électron ne sort que si cette énergie "
        "dépasse le travail d’extraction du métal.",
        photoelectric_effect,
    ),
    Schema(
        "physique/barriere_effet_tunnel.png",
        ("mecanique_quantique/24_puits_barriere_et_effet_tunnel.md",),
        "Onde quantique traversant une barrière",
        "Même lorsque E<V₀, la fonction d’onde pénètre dans la barrière et une petite onde "
        "transmise subsiste : c’est l’effet tunnel.",
        potential_barrier,
    ),
    Schema(
        "physique/stern_gerlach.png",
        (
            "mecanique_quantique/27_spin.md",
            "mecanique_quantique/20_physique_atomique_experimentale.md",
        ),
        "Expérience de Stern–Gerlach",
        "Un champ magnétique non uniforme sépare un faisceau en deux impacts distincts, révélant "
        "les deux résultats possibles du spin 1/2 selon l’axe mesuré.",
        stern_gerlach,
    ),
    Schema(
        "physique/sphere_bloch.png",
        (
            "mecanique_quantique/21_postulats_de_la_mecanique_quantique.md",
            "mecanique_quantique/27_spin.md",
            "mecanique_quantique/33_theorie_quantique_de_linformation.md",
            "mecanique_quantique/36_interpretations_de_la_mecanique_quantique.md",
        ),
        "Représentation d’un qubit sur la sphère de Bloch",
        "Les pôles représentent les états |0⟩ et |1⟩. Un point intermédiaire représente une "
        "superposition dont l’angle détermine les probabilités de mesure.",
        bloch_sphere,
    ),
    Schema(
        "physique/paire_intriquee.png",
        ("mecanique_quantique/31_intrication_quantique.md",),
        "Mesures sur une paire intriquée",
        "Chaque mesure locale est aléatoire, mais les deux séries de résultats présentent des "
        "corrélations déterminées par l’état global et les axes de mesure.",
        entangled_pair,
    ),
    Schema(
        "experiences/double_fente.png",
        (
            "mecanique_quantique/11_ondes.md",
            "mecanique_quantique/13_introduction_aux_idees_quantiques.md",
        ),
        "Expérience des deux fentes",
        "Deux chemins cohérents produisent des franges d’interférence. L’expérience révèle le "
        "comportement ondulatoire de la lumière et, dans ses versions modernes, de la matière.",
        double_slit_experiment,
    ),
    Schema(
        "experiences/rutherford.png",
        ("mecanique_quantique/20_physique_atomique_experimentale.md",),
        "Diffusion de particules alpha par une feuille d’or",
        "La plupart des particules traversent la feuille, mais quelques-unes sont fortement "
        "déviées : la charge positive et la masse sont concentrées dans un noyau minuscule.",
        rutherford_scattering,
    ),
    Schema(
        "experiences/franck_hertz.png",
        ("mecanique_quantique/20_physique_atomique_experimentale.md",),
        "Tube de Franck–Hertz",
        "Les électrons perdent leur énergie par paquets de 4,9 eV lors des collisions inélastiques "
        "avec le mercure, ce qui révèle des niveaux d’énergie atomiques discrets.",
        franck_hertz_experiment,
    ),
    Schema(
        "experiences/davisson_germer.png",
        ("mecanique_quantique/20_physique_atomique_experimentale.md",),
        "Diffraction d’électrons par un cristal",
        "Les pics angulaires de diffusion sur le nickel obéissent à une loi de diffraction et "
        "confirment la longueur d’onde de de Broglie λ=h/p.",
        electron_diffraction,
    ),
    Schema(
        "experiences/eclipse_1919.png",
        ("relativite_generale/25_tests_classiques_de_la_relativite_generale.md",),
        "Déviation de la lumière pendant l’éclipse de 1919",
        "La position apparente des étoiles proches du bord solaire est déplacée parce que leur "
        "lumière suit la géométrie courbe autour du Soleil.",
        eclipse_deflection,
    ),
    Schema(
        "experiences/pound_rebka.png",
        ("relativite_generale/25_tests_classiques_de_la_relativite_generale.md",),
        "Mesure du décalage gravitationnel Pound–Rebka",
        "Des rayons gamma parcourent verticalement la tour Jefferson. La différence de potentiel "
        "gravitationnel produit un très faible décalage de fréquence.",
        pound_rebka_experiment,
    ),
    Schema(
        "experiences/test_bell.png",
        ("mecanique_quantique/31_intrication_quantique.md",),
        "Test optique des inégalités de Bell",
        "Une source émet des photons intriqués vers deux analyseurs orientables. Les coïncidences "
        "mesurées pour plusieurs angles sont comparées aux bornes des théories locales.",
        bell_test_apparatus,
    ),
    Schema(
        "experiences/ligo.png",
        ("relativite_generale/28_ondes_gravitationnelles.md",),
        "Interféromètre LIGO",
        "Les deux bras perpendiculaires comparent des distances optiques. Une onde gravitationnelle "
        "allonge très légèrement un bras pendant qu’elle contracte l’autre.",
        ligo_interferometer,
    ),
    Schema(
        "experiences/eratosthene.png",
        (
            "relativite_generale/06_trigonometrie_et_geometrie.md",
            "relativite_generale/27_cosmologie_relativiste.md",
        ),
        "Mesure de la Terre par les ombres",
        "À Syène, le Soleil est presque vertical au solstice ; à Alexandrie, un gnomon produit une "
        "ombre. L’écart angulaire représente une fraction de la circonférence terrestre.",
        eratosthenes_shadows,
    ),
    Schema(
        "experiences/cavendish.png",
        ("relativite_generale/09_gravitation_newtonienne.md",),
        "Balance de torsion de Michell–Cavendish",
        "L’attraction entre grandes et petites masses fait tourner la barre et tord le fil. "
        "L’angle mesuré donne accès à une force gravitationnelle extrêmement faible.",
        cavendish_balance,
    ),
    Schema(
        "experiences/hafele_keating.png",
        (
            "relativite_restreinte/19_dilatation_du_temps_et_contraction_des_longueurs.md",
            "relativite_generale/11_relativite_restreinte.md",
        ),
        "Horloges atomiques transportées en avion",
        "Des horloges voyagent vers l’est et vers l’ouest puis sont comparées à une référence au "
        "sol. Vitesse et altitude produisent des corrections relativistes différentes.",
        flying_atomic_clocks,
    ),
)


def insert(course_path: str, schema: Schema) -> None:
    path = ROOT / course_path
    content = path.read_text(encoding="utf-8")
    relative = Path("..") / "assets" / "schemas" / schema.filename
    marker = f"<!-- schema:{schema.filename} -->"
    block = f"{marker}\n![{schema.title}]({relative.as_posix()})\n\n*{schema.caption}*\n"
    if marker in content:
        pattern = re.escape(marker) + r"\n!\[[^\n]*\]\([^\n]*\)\n\n\*[^\n]*\*\n?"
        content, count = re.subn(pattern, block, content, count=1)
        if count != 1:
            raise RuntimeError(f"Bloc de schéma illisible : {course_path}")
    else:
        heading = "## Exemple guidé\n"
        content = content.replace(heading, heading + "\n" + block, 1)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    for schema in SCHEMAS:
        target = ROOT / "assets" / "schemas" / schema.filename
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(schema.factory().png())
        for course in schema.courses:
            insert(course, schema)
    count = sum(len(schema.courses) for schema in SCHEMAS)
    print(f"{len(SCHEMAS)} schémas générés, {count} insertions dans les cours.")


if __name__ == "__main__":
    main()
