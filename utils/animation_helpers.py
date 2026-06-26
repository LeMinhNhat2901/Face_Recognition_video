from __future__ import annotations

import math
from typing import Iterable

import numpy as np
from manim import *


def make_eye(
    center=ORIGIN,
    width: float = 5.2,
    height: float = 2.15,
    iris_radius: float = 0.78,
    pupil_radius: float = 0.32,
    iris_color=BLUE,
    outline_color=WHITE,
    texture: bool = True,
) -> VGroup:
    top = ArcBetweenPoints(
        LEFT * width / 2,
        RIGHT * width / 2,
        angle=-TAU / 5,
        color=outline_color,
        stroke_width=3,
    )
    bottom = ArcBetweenPoints(
        LEFT * width / 2,
        RIGHT * width / 2,
        angle=TAU / 5,
        color=outline_color,
        stroke_width=3,
    )
    sclera = VGroup(top, bottom)

    iris = Circle(radius=iris_radius, color=iris_color, fill_opacity=0.75, stroke_width=2)
    pupil = Circle(radius=pupil_radius, color=BLACK, fill_opacity=1.0, stroke_width=1)
    highlight = Circle(radius=0.08, color=WHITE, fill_opacity=0.9, stroke_width=0)
    highlight.shift(UP * iris_radius * 0.35 + RIGHT * iris_radius * 0.3)

    texture_lines = VGroup()
    if texture:
        for i in range(36):
            angle = i * TAU / 36
            inner = pupil_radius * (1.12 + 0.08 * math.sin(i))
            outer = iris_radius * (0.84 + 0.1 * math.sin(2.3 * i))
            line = Line(
                np.array([inner * math.cos(angle), inner * math.sin(angle), 0]),
                np.array([outer * math.cos(angle), outer * math.sin(angle), 0]),
                color=WHITE,
                stroke_opacity=0.35,
                stroke_width=1.2,
            )
            texture_lines.add(line)

    eye = VGroup(sclera, iris, texture_lines, pupil, highlight)
    eye.move_to(center)
    return eye


def make_iris_strip(width: float = 7.2, height: float = 1.35, rows: int = 5, cols: int = 36) -> VGroup:
    strip = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.06,
        color=WHITE,
        stroke_opacity=0.55,
        fill_color="#101827",
        fill_opacity=1,
    )
    texture = VGroup()
    cell_w = width / cols
    for col in range(cols):
        x = -width / 2 + cell_w * (col + 0.5)
        phase = math.sin(col * 0.8)
        for row in range(rows):
            y = -height / 2 + height * (row + 0.5) / rows
            opacity = 0.2 + 0.45 * abs(math.sin(col * 0.6 + row * 1.3 + phase))
            dash = Line(
                [x - cell_w * 0.22, y, 0],
                [x + cell_w * 0.22, y + 0.04 * math.sin(col + row), 0],
                color=interpolate_color(BLUE, PURPLE, (row + 1) / rows),
                stroke_opacity=opacity,
                stroke_width=1.5,
            )
            texture.add(dash)
    return VGroup(strip, texture)


def make_bit_row(bits: Iterable[int], label: str, y: float, x0: float = -4.7, size: float = 0.28) -> VGroup:
    label_mob = Text(label, font_size=20, color=WHITE).move_to([x0 - 0.75, y, 0])
    cells = VGroup()
    for idx, bit in enumerate(bits):
        cell = Square(side_length=size)
        cell.set_stroke(WHITE, opacity=0.25, width=1)
        cell.set_fill("#172235" if bit == 0 else "#28334C", opacity=1)
        cell.move_to([x0 + idx * (size + 0.035), y, 0])
        digit = Text(str(bit), font_size=12, color=WHITE).move_to(cell)
        cells.add(VGroup(cell, digit))
    return VGroup(label_mob, cells)


def normal_curve(
    mean: float,
    sigma: float,
    scale: float,
    color,
    x_range=(0.0, 0.75),
    width: float = 6.2,
    height: float = 2.35,
) -> VMobject:
    points = []
    for x in np.linspace(x_range[0], x_range[1], 140):
        y = math.exp(-0.5 * ((x - mean) / sigma) ** 2)
        px = -width / 2 + (x - x_range[0]) / (x_range[1] - x_range[0]) * width
        py = y * height * scale
        points.append([px, py, 0])
    curve = VMobject(color=color, stroke_width=4)
    curve.set_points_smoothly(points)
    return curve
