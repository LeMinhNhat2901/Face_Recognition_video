from __future__ import annotations

import math
import random
import sys
from pathlib import Path

import numpy as np
from manim import *

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import CYAN, FONT_BODY, FONT_TITLE, GREEN, MUTED, PURPLE, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_bit_row, make_iris_strip


def play_part_5(self):
    target = getattr(self, "_section_target_seconds", 95) or 95
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("STEP 3: GABOR -> IRISCODE", active_stage=2)

    strip = make_iris_strip(width=7.4, height=1.35).move_to(RIGHT * 1.8 + UP * 1.7)
    strip_label = Text("clean iris strip", font=FONT_TITLE, font_size=24, color=TEXT, weight=BOLD, disable_ligatures=True)
    strip_label.next_to(strip, DOWN, buff=0.22)
    problem_specs = [("brightness", MUTED), ("noise", YELLOW), ("local patterns", CYAN), ("small distortions", PURPLE)]
    problem_chips = VGroup()
    for text, color in problem_specs:
        box = self.soft_box(1.55 if text != "small distortions" else 2.15, 0.42, color=color, fill_opacity=0.055, stroke_opacity=0.65)
        chip = Text(text, font=FONT_BODY, font_size=16, color=color, disable_ligatures=True)
        self.fit_to_box(chip, box.width - 0.2, 0.21).move_to(box)
        problem_chips.add(VGroup(box, chip))
    problem_chips.arrange(RIGHT, buff=0.12).next_to(strip_label, DOWN, buff=0.18)
    local_question = Text("Ask for local pattern, not exact brightness", font=FONT_BODY, font_size=23, color=YELLOW, disable_ligatures=True)
    local_question.to_edge(DOWN, buff=0.72)
    self.play(FadeIn(strip), FadeIn(strip_label), FadeIn(problem_chips, shift=UP * 0.08), run_time=rt(0.75))
    pause(2.5)
    self.play(FadeIn(local_question, shift=UP * 0.08), run_time=rt(0.45))
    pause(1.2)

    kernel_frame = Square(side_length=2.25, color=WHITE, stroke_opacity=0.55)
    wave_lines = VGroup()
    for y in np.linspace(-0.9, 0.9, 13):
        pts = []
        for x in np.linspace(-0.9, 0.9, 60):
            envelope = math.exp(-2.2 * (x * x + y * y))
            pts.append([x, y + 0.05 * envelope * math.sin(18 * x), 0])
        curve = VMobject(color=interpolate_color(CYAN, PURPLE, (y + 0.9) / 1.8), stroke_width=2)
        curve.set_points_smoothly(pts)
        wave_lines.add(curve)
    kernel = VGroup(kernel_frame, wave_lines).move_to(LEFT * 4.7 + UP * 1.7)
    label_kernel = Text("2D Gabor wavelet", font=FONT_TITLE, font_size=22, color=TEXT, disable_ligatures=True).next_to(kernel, DOWN, buff=0.2)
    self.play(FadeOut(problem_chips), FadeOut(local_question), FadeIn(kernel), FadeIn(label_kernel), run_time=rt(0.75))
    pause(2.4)

    scanner = Square(side_length=1.0, color=YELLOW, stroke_width=4).move_to(strip.get_left() + RIGHT * 0.8)
    phase_plane = Axes(
        x_range=[-1, 1, 1],
        y_range=[-1, 1, 1],
        x_length=2.1,
        y_length=2.1,
        tips=False,
        axis_config={"stroke_color": MUTED, "stroke_width": 2},
    ).move_to(LEFT * 4.5 + DOWN * 1.75)
    phase_dot = Dot(phase_plane.c2p(0.7, 0.45), color=YELLOW, radius=0.06)
    phase_vec = Arrow(phase_plane.c2p(0, 0), phase_dot.get_center(), buff=0, color=YELLOW, stroke_width=3)
    phase_label = Text("phase", font=FONT_TITLE, font_size=20, color=YELLOW, disable_ligatures=True).next_to(phase_plane, DOWN, buff=0.12)
    self.play(FadeOut(strip_label), FadeIn(scanner), FadeIn(phase_plane), GrowArrow(phase_vec), FadeIn(phase_dot), FadeIn(phase_label), run_time=rt(0.8))
    pause(4.0)
    for pos, angle in zip([0.18, 0.38, 0.58, 0.78], [0.8, 2.4, 3.6, 5.2]):
        target_x = strip.get_left()[0] + 7.4 * pos
        new_dot = Dot(phase_plane.c2p(math.cos(angle) * 0.75, math.sin(angle) * 0.75), color=YELLOW, radius=0.06)
        new_vec = Arrow(phase_plane.c2p(0, 0), new_dot.get_center(), buff=0, color=YELLOW, stroke_width=3)
        self.play(
            scanner.animate.move_to([target_x, strip.get_center()[1], 0]),
            Transform(phase_dot, new_dot),
            Transform(phase_vec, new_vec),
            run_time=rt(0.5),
        )
        pause(1.1)

    quadrants = VGroup(
        Text("00", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).move_to(phase_plane.c2p(0.55, 0.55)),
        Text("01", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).move_to(phase_plane.c2p(-0.55, 0.55)),
        Text("10", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).move_to(phase_plane.c2p(-0.55, -0.55)),
        Text("11", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).move_to(phase_plane.c2p(0.55, -0.55)),
    )
    bits = [random.randint(0, 1) for _ in range(48)]
    bit_row = make_bit_row(bits, "IRISCODE", y=-2.72, x0=-2.25, size=0.17)
    bit_title = Text("phase to quantized bits", font=FONT_TITLE, font_size=25, color=GREEN, disable_ligatures=True).move_to(RIGHT * 2.65 + DOWN * 1.35)
    self.play(FadeIn(quadrants), FadeIn(bit_title), run_time=rt(0.45))
    pause(4.5)
    self.play(LaggedStartMap(FadeIn, bit_row[1], lag_ratio=0.015), FadeIn(bit_row[0]), run_time=rt(1.0))
    pause(5.4)
    final = self.idea_caption("Texture to Bits", color=YELLOW)
    self.play(ReplacementTransform(bit_title, final), run_time=rt(0.55))
    pause(4.0)
    self.hold_section()
    self.clear_scene()


class IrisPart4GaborIrisCode(IrisBaseScene):
    """5:35-7:10 - Gabor encoding and IrisCode."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s04_gabor_iriscode")
        self.render_section(lambda: play_part_5(self), self.section_duration("s04_gabor_iriscode", 95))
