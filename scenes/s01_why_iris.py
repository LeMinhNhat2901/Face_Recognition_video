from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from config import BLUE, CYAN, FONT_BODY, FONT_TITLE, GREEN, MUTED, PURPLE, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_eye


def random_texture_panel(title: str, center, color, phase: float = 0.0):
    frame = RoundedRectangle(width=4.2, height=2.55, corner_radius=0.12, color=color, fill_color="#101827", fill_opacity=1)
    title_mob = Text(title, font=FONT_TITLE, font_size=22, color=TEXT, disable_ligatures=True).next_to(frame, UP, buff=0.18)
    iris = Circle(radius=0.73, color=color, fill_color=interpolate_color(color, BLACK, 0.48), fill_opacity=0.72, stroke_width=2.2)
    pupil = Circle(radius=0.24, color=BLACK, fill_color=BLACK, fill_opacity=1, stroke_width=1)
    rings = VGroup(
        Circle(radius=0.43, color=interpolate_color(color, WHITE, 0.4), stroke_width=1.2, stroke_opacity=0.45),
        Circle(radius=0.61, color=interpolate_color(color, WHITE, 0.25), stroke_width=1.1, stroke_opacity=0.35),
    )
    fibers = VGroup()
    for i in range(56):
        angle = TAU * i / 56
        wobble = 0.08 * math.sin(i * 1.7 + phase) + 0.04 * math.sin(i * 3.1 + phase)
        inner = 0.27 + 0.035 * math.sin(i * 0.9 + phase)
        outer = 0.66 + wobble
        start = np.array([inner * math.cos(angle), inner * math.sin(angle), 0])
        end_angle = angle + 0.12 * math.sin(i * 0.43 + phase)
        end = np.array([outer * math.cos(end_angle), outer * math.sin(end_angle), 0])
        fiber = Line(start, end, color=interpolate_color(color, WHITE, 0.52), stroke_width=1.15, stroke_opacity=0.62)
        fibers.add(fiber)
    crypts = VGroup()
    for i in range(12):
        angle = TAU * i / 12 + phase * 0.28
        radius = 0.39 + 0.18 * abs(math.sin(i * 1.13 + phase))
        crypts.add(Dot([radius * math.cos(angle), radius * math.sin(angle), 0], radius=0.025, color=interpolate_color(color, BLACK, 0.2)).set_opacity(0.75))
    iris_group = VGroup(iris, rings, fibers, crypts, pupil).move_to(frame.get_center() + UP * 0.18)
    bit_cells = VGroup()
    for i in range(22):
        raw = math.sin((i + 1) * 2.17 + phase * 3.4) + math.sin((i + 3) * 0.71 + phase)
        bit = 1 if raw > 0 else 0
        cell = Rectangle(width=0.12, height=0.16, color=color, stroke_width=0.6, stroke_opacity=0.7)
        cell.set_fill(YELLOW if bit else BLUE, opacity=0.72 if bit else 0.45)
        bit_cells.add(cell)
    bit_cells.arrange(RIGHT, buff=0.025).move_to(frame.get_center() + DOWN * 0.93)
    code_label = Text("IrisCode preview", font=FONT_BODY, font_size=13, color=MUTED, disable_ligatures=True)
    code_label.next_to(bit_cells, UP, buff=0.08)
    note_bg = RoundedRectangle(width=1.75, height=0.24, corner_radius=0.04, color=color, stroke_opacity=0.28, fill_color="#0B1220", fill_opacity=0.82)
    note = Text("synthetic iris map", font=FONT_TITLE, font_size=13, color=interpolate_color(TEXT, color, 0.18), weight=BOLD, disable_ligatures=True)
    note_group = VGroup(note_bg, note).move_to(frame.get_center() + DOWN * 1.14)
    group = VGroup(frame, iris_group, bit_cells, code_label, title_mob, note_bg, note).move_to(center)
    title_mob.next_to(frame, UP, buff=0.18)
    note_group.move_to(frame.get_center() + DOWN * 1.14)
    return group


def comparison_badge(top: str, bottom: str, color=YELLOW):
    neq = MathTex(r"\ne", font_size=64, color=color)
    top_text = Text(top, font=FONT_BODY, font_size=22, color=TEXT, disable_ligatures=True)
    bottom_text = Text(bottom, font=FONT_BODY, font_size=20, color=color, disable_ligatures=True)
    badge = VGroup(top_text, neq, bottom_text).arrange(DOWN, buff=0.08)
    return badge


def play_part_2(self):
    target = getattr(self, "_section_target_seconds", 60) or 60
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("WHY THE IRIS?", active_stage=0)

    external_eye = self.optional_image("eye_main", width=5.6)
    if external_eye is not None:
        eye = Group(external_eye)
        eye.move_to(LEFT * 2.1)
        pupil_anchor = eye.get_center() + RIGHT * 0.09 + DOWN * 0.16
        iris_center = pupil_anchor
        iris_anchor = iris_center + RIGHT * 0.82 + UP * 0.02
        sclera_anchor = eye.get_center() + LEFT * 1.55 + DOWN * 0.18
        self.play(FadeIn(eye), run_time=rt(0.9))
    else:
        eye = make_eye(width=6.4, height=2.45, iris_radius=0.85, pupil_radius=0.34, iris_color=PURPLE)
        eye.move_to(LEFT * 2.1)
        pupil_anchor = eye[3].get_center()
        iris_center = eye[1].get_center()
        iris_anchor = eye[1].get_center() + RIGHT * 0.65
        sclera_anchor = eye[0].get_center() + LEFT * 1.5
        self.play(Create(eye), run_time=rt(0.9))

    alt_specs = [("Face?", BLUE), ("Password?", YELLOW), ("Fingerprint?", GREEN)]
    alternatives = VGroup()
    for text, color in alt_specs:
        chip_box = self.soft_box(1.72 if text != "Fingerprint?" else 2.18, 0.42, color=color, fill_opacity=0.065, stroke_opacity=0.68)
        chip_text = Text(text, font=FONT_TITLE, font_size=18, color=color, weight=BOLD, disable_ligatures=True)
        self.fit_to_box(chip_text, chip_box.width - 0.24, 0.22).move_to(chip_box)
        alternatives.add(VGroup(chip_box, chip_text))
    alternatives.arrange(RIGHT, buff=0.16).move_to(RIGHT * 3.18 + UP * 1.78)

    labels = VGroup(
        Text("Pupil", font=FONT_TITLE, font_size=22, color=TEXT, disable_ligatures=True).move_to(RIGHT * 3.0 + UP * 0.65),
        Text("Iris", font=FONT_TITLE, font_size=22, color=PURPLE, disable_ligatures=True).move_to(RIGHT * 3.0),
        Text("Sclera", font=FONT_TITLE, font_size=22, color=TEXT, disable_ligatures=True).move_to(RIGHT * 3.0 + DOWN * 0.65),
    )
    pointers = VGroup(
        Arrow(labels[0].get_left(), pupil_anchor, buff=0.08, color=TEXT, stroke_width=2),
        Arrow(labels[1].get_left(), iris_anchor, buff=0.08, color=PURPLE, stroke_width=2),
        Arrow(labels[2].get_left(), sclera_anchor, buff=0.08, color=TEXT, stroke_width=2),
    )
    self.play(FadeIn(alternatives, shift=UP * 0.08), run_time=rt(0.55))
    pause(0.65)
    self.play(FadeOut(alternatives), LaggedStart(FadeIn(labels), Create(pointers), lag_ratio=0.2), run_time=rt(0.8))
    pause(6.4)

    zoom_ring = Ellipse(width=1.72, height=1.48, color=YELLOW, stroke_width=4).move_to(iris_center + LEFT * 0.01)
    self.play(Create(zoom_ring), run_time=rt(0.4))
    pulse = zoom_ring.copy().set_stroke(YELLOW, opacity=0.35, width=2)
    self.play(pulse.animate.scale(1.28).set_opacity(0), run_time=rt(1.2))
    pause(2.8)
    texture_a = random_texture_panel("Twin A", LEFT * 3.35 + DOWN * 0.55, BLUE)
    texture_b = random_texture_panel("Twin B", RIGHT * 3.35 + DOWN * 0.55, BLUE, phase=1.7)
    twin_badge = comparison_badge("identical twins", "different iris maps").move_to(DOWN * 0.35)
    self.play(
        FadeOut(labels),
        FadeOut(pointers),
        eye.animate.scale(0.45).to_corner(UL, buff=0.75),
        FadeOut(zoom_ring),
        run_time=rt(0.8),
    )
    self.play(FadeIn(texture_a, shift=UP * 0.2), FadeIn(texture_b, shift=UP * 0.2), FadeIn(twin_badge), run_time=rt(0.7))
    pause(10.0)
    not_same = self.idea_caption("Biology is already a map", color=YELLOW)
    self.play(Write(not_same), run_time=rt(0.55))
    pause(3.2)

    left_eye = random_texture_panel("Left eye", LEFT * 3.35 + DOWN * 0.55, GREEN, phase=2.6)
    right_eye = random_texture_panel("Right eye", RIGHT * 3.35 + DOWN * 0.55, CYAN, phase=4.1)
    left_right_badge = comparison_badge("same person", "left and right differ", color=CYAN).move_to(DOWN * 0.35)
    self.play(Transform(texture_a, left_eye), Transform(texture_b, right_eye), Transform(twin_badge, left_right_badge), run_time=rt(0.9))
    pause(9.5)
    bridge = Text("stable, textured, hard to imitate", font=FONT_BODY, font_size=25, color=TEXT, disable_ligatures=True)
    bridge.next_to(not_same, UP, buff=0.18)
    self.play(FadeIn(bridge, shift=UP * 0.15), run_time=rt(0.5))
    pause(3.5)
    self.hold_section()
    self.clear_scene()


class IrisPart1WhyIris(IrisBaseScene):
    """1:00-2:00 - Why the iris."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s01_why_iris")
        self.render_section(lambda: play_part_2(self), self.section_duration("s01_why_iris", 60))
