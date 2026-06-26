from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from manim import *

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from config import BLUE, CYAN, FONT_BODY, FONT_TITLE, GREEN, MUTED, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_eye


def snake_curve(center, radius: float, color, wiggle: float):
    pts = []
    for i in range(96):
        t = TAU * i / 96
        r = radius + wiggle * math.sin(3 * t + 0.4) + wiggle * 0.55 * math.sin(7 * t)
        pts.append(np.array(center) + np.array([r * math.cos(t), r * math.sin(t), 0]))
    pts.append(pts[0])
    curve = VMobject(color=color, stroke_width=4)
    curve.set_points_smoothly(pts)
    return curve


def fourier_reconstruction_panel():
    frame = RoundedRectangle(width=6.25, height=4.35, corner_radius=0.12, color=WHITE, stroke_opacity=0.28)
    title = Text("Fourier boundary model", font=FONT_TITLE, font_size=20, color=TEXT, weight=BOLD, disable_ligatures=True)
    title.move_to(frame.get_center() + UP * 1.98)

    raw = snake_curve(ORIGIN, 0.58, MUTED, 0.1).set_stroke(MUTED, width=2.2, opacity=0.55)
    smooth = snake_curve(ORIGIN, 0.58, YELLOW, 0.035).set_stroke(YELLOW, width=3.2)
    samples = VGroup(*[Dot(p, radius=0.025, color=GREEN) for p in raw.get_points()[::10]])
    boundary = VGroup(raw, smooth, samples).move_to(frame.get_center() + LEFT * 2.12 + UP * 0.72)

    circle_guess = Circle(radius=0.48, color=RED, stroke_width=2.5).move_to(boundary)
    guess_label = Text("M = 1", font=FONT_BODY, font_size=18, color=RED, disable_ligatures=True).next_to(circle_guess, DOWN, buff=0.12)
    final_label = Text("M = 17 pupil", font=FONT_BODY, font_size=18, color=GREEN, disable_ligatures=True).next_to(boundary, DOWN, buff=0.12)

    origin = frame.get_center() + RIGHT * 1.34 + UP * 1.25
    vectors = VGroup()
    start = origin
    for vec, color in [(RIGHT * 0.62 + UP * 0.18, CYAN), (RIGHT * 0.38 + DOWN * 0.36, YELLOW), (RIGHT * 0.26 + UP * 0.22, GREEN)]:
        arrow = Arrow(start, start + vec, buff=0, color=color, stroke_width=3, max_tip_length_to_length_ratio=0.18)
        vectors.add(arrow)
        start = start + vec
    trace = VMobject(color=GREEN, stroke_width=2.6)
    trace.set_points_smoothly([
        origin + RIGHT * 0.15 + DOWN * 0.58,
        origin + RIGHT * 0.58 + DOWN * 0.42,
        origin + RIGHT * 0.86 + DOWN * 0.68,
        origin + RIGHT * 1.24 + DOWN * 0.48,
        origin + RIGHT * 1.48 + DOWN * 0.66,
    ])

    flow = MathTex(r"r_\theta \;\to\; C_k \;\to\; R_\theta", font_size=25, color=TEXT)
    formula_1 = MathTex(r"C_k=\sum_{\theta=0}^{N-1} r_\theta e^{-2\pi i k\theta/N}", font_size=21, color=YELLOW)
    formula_2 = MathTex(r"R_\theta=\frac{1}{N}\sum_{k=0}^{M-1} C_k e^{2\pi i k\theta/N}", font_size=21, color=CYAN)
    coeffs = VGroup(flow, formula_1, formula_2).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
    coeffs.move_to(frame.get_center() + RIGHT * 1.42 + DOWN * 0.86)
    note_box = RoundedRectangle(width=2.05, height=0.28, corner_radius=0.05, color=YELLOW, stroke_opacity=0.28, fill_color="#0B1220", fill_opacity=0.78)
    note = Text("more terms = more freedom", font=FONT_BODY, font_size=11, color=TEXT, weight=BOLD, disable_ligatures=True)
    note_group = VGroup(note_box, note).move_to(frame.get_center() + LEFT * 1.72 + DOWN * 1.34)

    slider_line = Line(LEFT * 1.08, RIGHT * 1.08, color=MUTED, stroke_width=2)
    slider_dots = VGroup(
        Dot(slider_line.point_from_proportion(0.0), color=RED, radius=0.04),
        Dot(slider_line.point_from_proportion(0.38), color=YELLOW, radius=0.04),
        Dot(slider_line.point_from_proportion(1.0), color=GREEN, radius=0.04),
    )
    slider_labels = VGroup(
        Text("1", font=FONT_BODY, font_size=15, color=RED, disable_ligatures=True).next_to(slider_dots[0], DOWN, buff=0.08),
        Text("5", font=FONT_BODY, font_size=15, color=YELLOW, disable_ligatures=True).next_to(slider_dots[1], DOWN, buff=0.08),
        Text("17", font=FONT_BODY, font_size=15, color=GREEN, disable_ligatures=True).next_to(slider_dots[2], DOWN, buff=0.08),
    )
    slider = VGroup(slider_line, slider_dots, slider_labels).move_to(frame.get_center() + LEFT * 1.72 + DOWN * 1.84)

    group = VGroup(frame, title, circle_guess, boundary, guess_label, final_label, vectors, trace, coeffs, note_group, slider)
    final_label.set_opacity(0)
    group.to_corner(UR, buff=0.25).shift(DOWN * 0.42)
    return group


def play_part_3(self):
    target = getattr(self, "_section_target_seconds", 105) or 105
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("STEP 1: SEGMENTATION", active_stage=1)

    external_eye = self.optional_image("eye_main", width=5.75)
    if external_eye is not None:
        eye = Group(external_eye)
        eye.move_to(LEFT * 2.85)
        pupil_center = eye.get_center()
        iris_center = eye.get_center()
    else:
        eye = make_eye(width=6.05, height=2.3, iris_radius=0.82, pupil_radius=0.3, iris_color=BLUE)
        eye.set_color(GRAY_B)
        eye[1].set_fill(GRAY_D, opacity=0.95)
        eye[3].set_fill(BLACK, opacity=1)
        eye.move_to(LEFT * 2.85)
        pupil_center = eye[3].get_center()
        iris_center = eye[1].get_center()
    caption = Text("Captured eye image", font=FONT_BODY, font_size=22, color=MUTED, disable_ligatures=True).next_to(eye, DOWN, buff=0.35)
    self.play(FadeIn(eye), FadeIn(caption), run_time=rt(0.8))
    question = Text("Where exactly is the iris?", font=FONT_TITLE, font_size=34, color=TEXT, weight=BOLD, disable_ligatures=True)
    question.to_edge(DOWN, buff=0.62)
    self.play(Write(question), run_time=rt(0.65))
    challenge_box = self.soft_box(4.25, 2.25, color=CYAN, fill_opacity=0.055, stroke_opacity=0.68)
    challenge_title = Text("Find the real region", font=FONT_TITLE, font_size=25, color=TEXT, weight=BOLD, disable_ligatures=True)
    challenge_items = VGroup()
    for text, color in [
        ("inner boundary", GREEN),
        ("outer boundary", CYAN),
        ("eyelids", TEXT),
        ("reflections", YELLOW),
        ("eyelashes", RED),
    ]:
        dot = Dot(radius=0.045, color=color)
        item = Text(text, font=FONT_BODY, font_size=19, color=color, disable_ligatures=True)
        challenge_items.add(VGroup(dot, item).arrange(RIGHT, buff=0.16))
    challenge_items.arrange(DOWN, buff=0.12, aligned_edge=LEFT)
    challenge_group = VGroup(challenge_title, challenge_items).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
    challenge = VGroup(challenge_box, challenge_group).to_edge(RIGHT, buff=0.72).shift(UP * 0.55)
    challenge_group.move_to(challenge_box)
    self.play(FadeIn(challenge, shift=LEFT * 0.12), run_time=rt(0.65))
    pause(3.0)

    naive = VGroup(
        Circle(radius=0.42, color=RED, stroke_width=4).move_to(pupil_center + LEFT * 0.18 + UP * 0.05),
        Circle(radius=1.12, color=RED, stroke_width=4).move_to(pupil_center + LEFT * 0.18 + UP * 0.05),
    )
    too_simple = Text("Two perfect circles?", font=FONT_TITLE, font_size=28, color=RED, disable_ligatures=True).next_to(naive, RIGHT, buff=0.4)
    self.play(FadeOut(question), FadeOut(challenge), Create(naive), FadeIn(too_simple), run_time=rt(0.7))
    pause(5.4)
    not_enough = Text("Real eyes are not that polite.", font=FONT_BODY, font_size=24, color=TEXT, disable_ligatures=True)
    not_enough.next_to(too_simple, DOWN, buff=0.28)
    self.play(FadeIn(not_enough, shift=UP * 0.1), run_time=rt(0.45))
    self.play(naive.animate.shift(RIGHT * 0.08), run_time=rt(0.08))
    self.play(naive.animate.shift(LEFT * 0.16), run_time=rt(0.08))
    self.play(naive.animate.shift(RIGHT * 0.08), run_time=rt(0.08))
    pause(2.4)
    self.play(FadeOut(naive), FadeOut(too_simple), FadeOut(not_enough), run_time=rt(0.45))

    pupil_snake = snake_curve(center=pupil_center, radius=0.38, color=GREEN, wiggle=0.09)
    iris_snake = snake_curve(center=iris_center, radius=1.0, color=CYAN, wiggle=0.14)
    dots = VGroup(*[Dot(p, radius=0.035, color=GREEN) for p in pupil_snake.get_points()[::8]])
    contour_box = self.soft_box(4.35, 1.45, color=GREEN, fill_opacity=0.055, stroke_opacity=0.65)
    contour_title = Text("Active contour", font=FONT_TITLE, font_size=30, color=GREEN, weight=BOLD, disable_ligatures=True)
    contour_sub = Text("soft loop follows image edges", font=FONT_BODY, font_size=21, color=TEXT, disable_ligatures=True)
    self.fit_to_box(contour_title, 3.75, 0.34)
    self.fit_to_box(contour_sub, 3.75, 0.28)
    contour_text = VGroup(contour_title, contour_sub).arrange(DOWN, buff=0.18).move_to(contour_box)
    contour_panel = VGroup(contour_box, contour_text).to_edge(RIGHT, buff=0.7).shift(UP * 1.0)
    self.play(FadeIn(contour_panel, shift=LEFT * 0.12), LaggedStartMap(FadeIn, dots, lag_ratio=0.05), run_time=rt(0.8))
    pause(4.0)
    self.play(ReplacementTransform(dots, pupil_snake), run_time=rt(0.55))
    fitted_pupil = snake_curve(center=pupil_center, radius=0.345, color=GREEN, wiggle=0.025)
    fitted_iris = snake_curve(center=iris_center, radius=0.93, color=CYAN, wiggle=0.035)
    self.play(Transform(pupil_snake, fitted_pupil), run_time=rt(0.85))
    pause(3.0)
    self.play(Create(iris_snake), run_time=rt(0.6))
    self.play(Transform(iris_snake, fitted_iris), run_time=rt(0.85))
    pause(4.8)

    eyelids = VGroup(
        ArcBetweenPoints(LEFT * 2.2, RIGHT * 2.2, angle=-0.55, color=WHITE, stroke_width=4),
        ArcBetweenPoints(LEFT * 2.15 + DOWN * 0.45, RIGHT * 2.15 + DOWN * 0.45, angle=0.32, color=WHITE, stroke_width=4),
    ).move_to(eye.get_center())
    eyelid_note = Text("occlusions stay explicit", font=FONT_BODY, font_size=22, color=TEXT, disable_ligatures=True)
    self.fit_to_box(eyelid_note, 3.75, 0.3)
    eyelid_note.next_to(contour_panel, DOWN, buff=0.22)
    self.play(Create(eyelids), FadeIn(eyelid_note, shift=UP * 0.1), run_time=rt(0.7))
    pause(4.4)

    fourier = fourier_reconstruction_panel()
    self.play(FadeOut(contour_panel), FadeOut(eyelid_note), FadeIn(fourier[0:3], shift=LEFT * 0.18), run_time=rt(0.75))
    self.play(FadeIn(fourier[3]), run_time=rt(0.45))
    self.play(ReplacementTransform(fourier[2], fourier[3][1].copy()), FadeIn(fourier[5]), FadeOut(fourier[4]), run_time=rt(0.85))
    self.play(LaggedStart(*[GrowArrow(v) for v in fourier[6]], lag_ratio=0.18), Create(fourier[7]), run_time=rt(1.05))
    self.play(Write(fourier[8]), FadeIn(fourier[9]), FadeIn(fourier[10]), run_time=rt(0.85))
    pause(4.2)
    insight = self.idea_caption("Find the boundary", color=YELLOW)
    self.play(Write(insight), run_time=rt(0.7))
    pause(3.5)
    self.hold_section()
    self.clear_scene()


class IrisPart2Segmentation(IrisBaseScene):
    """2:00-3:45 - Segmentation."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s02_segmentation")
        self.render_section(lambda: play_part_3(self), self.section_duration("s02_segmentation", 105))
