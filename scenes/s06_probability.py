from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from config import CYAN, FONT_BODY, FONT_CODE, FONT_TITLE, GREEN, MUTED, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import normal_curve


def play_part_7(self):
    target = getattr(self, "_section_target_seconds", 60) or 60
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    label = self.section_label("STEP 5: PROBABILITY", active_stage=3)

    trust_box = self.soft_box(8.7, 1.0, color=YELLOW, fill_opacity=0.055, stroke_opacity=0.72)
    trust_question = Text("Why should counting bits be reliable?", font=FONT_TITLE, font_size=32, color=TEXT, weight=BOLD, disable_ligatures=True)
    self.fit_to_box(trust_question, 8.05, 0.42).move_to(trust_box)
    trust = VGroup(trust_box, trust_question).move_to(UP * 0.55)
    reduced = Text("eye  ->  bits  ->  disagreements", font=FONT_CODE, font_size=25, color=MUTED, disable_ligatures=True)
    reduced.next_to(trust, DOWN, buff=0.34)
    self.play(FadeIn(trust, shift=UP * 0.08), FadeIn(reduced, shift=UP * 0.08), run_time=rt(0.7))
    pause(2.7)
    self.play(FadeOut(trust), FadeOut(reduced), run_time=rt(0.45))

    coin_source = VGroup(*[Circle(radius=0.12, color=YELLOW, fill_color=YELLOW, fill_opacity=0.85) for _ in range(42)])
    coin_source.arrange_in_grid(rows=3, cols=14, buff=0.11).move_to(UP * 1.85)
    toss_label = Text("Different eyes behave like coin tosses", font=FONT_TITLE, font_size=30, color=TEXT, weight=BOLD, disable_ligatures=True)
    toss_label.to_edge(UP, buff=0.75)
    self.play(FadeIn(toss_label), FadeIn(coin_source), run_time=rt(0.7))
    coin_labels = VGroup(
        Text("same", font=FONT_BODY, font_size=20, color=GREEN, disable_ligatures=True),
        Text("different", font=FONT_BODY, font_size=20, color=RED, disable_ligatures=True),
        Text("heads", font=FONT_BODY, font_size=18, color=MUTED, disable_ligatures=True),
        Text("tails", font=FONT_BODY, font_size=18, color=MUTED, disable_ligatures=True),
    ).arrange(RIGHT, buff=0.26).next_to(coin_source, DOWN, buff=0.32)
    self.play(FadeIn(coin_labels, shift=UP * 0.08), run_time=rt(0.45))
    pause(4.0)

    bars = VGroup()
    values = [1, 2, 4, 7, 11, 15, 19, 22, 20, 16, 11, 7, 4, 2, 1]
    for i, val in enumerate(values):
        bar = Rectangle(width=0.32, height=val * 0.08, color=CYAN, fill_opacity=0.75, stroke_width=0)
        bar.move_to(LEFT * 2.4 + RIGHT * i * 0.34 + DOWN * 1.8 + UP * bar.height / 2)
        bars.add(bar)
    axis = Line(LEFT * 3.0, RIGHT * 3.0, color=MUTED).move_to(DOWN * 1.8)
    center = DashedLine(DOWN * 2.0, UP * 1.0, color=YELLOW, dash_length=0.08).move_to(DOWN * 0.5)
    center_label = Text("HD = 0.5", font=FONT_BODY, font_size=18, color=YELLOW, disable_ligatures=True)
    center_label.move_to(RIGHT * 2.75 + DOWN * 1.48)
    self.play(FadeOut(coin_labels), coin_source.animate.arrange_in_grid(rows=6, cols=7, buff=0.08).move_to(LEFT * 4.6), run_time=rt(0.65))
    self.play(Create(axis), LaggedStartMap(GrowFromEdge, bars, edge=DOWN, lag_ratio=0.03), run_time=rt(0.8))
    self.play(Create(center), FadeIn(center_label), run_time=rt(0.45))
    concentrate = Text("many comparisons concentrate near 0.5", font=FONT_BODY, font_size=23, color=YELLOW, disable_ligatures=True)
    self.fit_to_box(concentrate, 4.9, 0.3)
    concentrate.move_to(RIGHT * 1.55 + UP * 0.78)
    self.play(FadeIn(concentrate, shift=UP * 0.08), run_time=rt(0.45))
    corr_note = Text("correlated bits behave like fewer independent tosses", font=FONT_BODY, font_size=21, color=TEXT, disable_ligatures=True)
    self.fit_to_box(corr_note, 6.2, 0.28)
    corr_note.move_to(RIGHT * 1.6 + DOWN * 2.86)
    cluster_marks = VGroup(
        SurroundingRectangle(VGroup(*coin_source[:7]), color=YELLOW, buff=0.06, corner_radius=0.05, stroke_width=2),
        SurroundingRectangle(VGroup(*coin_source[14:21]), color=YELLOW, buff=0.06, corner_radius=0.05, stroke_width=2),
        SurroundingRectangle(VGroup(*coin_source[28:35]), color=YELLOW, buff=0.06, corner_radius=0.05, stroke_width=2),
    )
    self.play(Create(cluster_marks), FadeIn(corr_note), run_time=rt(0.55))
    pause(4.2)

    graph_frame = RoundedRectangle(width=7.05, height=3.35, corner_radius=0.12, color=WHITE, stroke_opacity=0.28)
    graph_frame.move_to(RIGHT * 2.05 + UP * 0.02)
    curve_origin = graph_frame.get_center() + DOWN * 0.82
    ideal = normal_curve(mean=0.5, sigma=0.035, scale=0.78, color=MUTED, width=5.65, height=2.05).set_stroke(opacity=0.55, width=3).move_to(curve_origin)
    impostor = normal_curve(mean=0.5, sigma=0.075, scale=0.74, color=CYAN, width=5.65, height=2.05).move_to(curve_origin)
    genuine = normal_curve(mean=0.31, sigma=0.055, scale=0.52, color=GREEN, width=5.65, height=2.05).move_to(curve_origin)
    threshold = DashedLine(DOWN * 1.18, UP * 1.18, color=RED, dash_length=0.09).move_to(graph_frame.get_center() + RIGHT * 0.1 + DOWN * 0.04)
    ideal_label = Text("ideal independent bits", font=FONT_BODY, font_size=17, color=MUTED, disable_ligatures=True)
    ideal_label.move_to(graph_frame.get_center() + RIGHT * 0.42 + UP * 1.22)
    real_label = Text("real correlated bits", font=FONT_BODY, font_size=20, color=CYAN, disable_ligatures=True)
    real_label.move_to(graph_frame.get_center() + RIGHT * 2.13 + UP * 1.0)
    same_label = Text("same eye", font=FONT_BODY, font_size=20, color=GREEN, disable_ligatures=True)
    same_label.move_to(graph_frame.get_center() + LEFT * 2.35 + UP * 0.78)
    threshold_label = Text("HD cutoff", font=FONT_BODY, font_size=14, color=RED, disable_ligatures=True)
    threshold_label.move_to(graph_frame.get_corner(UL) + RIGHT * 0.72 + DOWN * 0.24)
    ideal_peak = ideal.get_top() + RIGHT * 0.9417
    impostor_peak = impostor.get_top() + RIGHT * 0.9417
    genuine_peak = genuine.get_top() + LEFT * 0.4897
    
    graph_labels = VGroup(
        ideal_label,
        real_label,
        same_label,
        threshold_label,
        Line(ideal_label.get_bottom() + DOWN * 0.05, ideal_peak + UP * 0.03, color=MUTED, stroke_width=1.4),
        Line(real_label.get_bottom() + DOWN * 0.05, impostor_peak + RIGHT * 0.04 + UP * 0.02, color=CYAN, stroke_width=1.6),
        Line(same_label.get_right() + RIGHT * 0.05, genuine_peak + LEFT * 0.04 + UP * 0.02, color=GREEN, stroke_width=1.6),
    )
    binomial = MathTex(r"P(m)=\binom{N}{m}p^m(1-p)^{N-m}", font_size=34, color=YELLOW)
    effective = MathTex(r"N_{\mathrm{effective}}<N_{\mathrm{raw\ bits}}", font_size=32, color=TEXT)
    formula_stack = VGroup(binomial, effective).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.16)
    formula_stack.scale(0.88, about_edge=DOWN)
    self.play(
        FadeOut(coin_source),
        FadeOut(cluster_marks),
        FadeOut(corr_note),
        FadeOut(concentrate),
        FadeOut(bars),
        FadeOut(axis),
        FadeOut(center),
        FadeOut(center_label),
        FadeIn(graph_frame),
        run_time=rt(0.45),
    )
    self.play(Create(ideal), Create(impostor), Create(genuine), Create(threshold), FadeIn(graph_labels), Write(formula_stack), run_time=rt(1.0))
    tail_note = Text("tails drop quickly: unusually similar codes are unlikely by chance", font=FONT_BODY, font_size=22, color=YELLOW, disable_ligatures=True)
    self.fit_to_box(tail_note, 8.0, 0.3)
    tail_note.next_to(graph_frame, UP, buff=0.25)
    random_test = MathTex(r"H_0:\ \mathrm{independent\ irises}", r"\quad\Longrightarrow\quad", r"HD\approx0.5", font_size=30, color=TEXT)
    random_test.to_edge(DOWN, buff=0.28)
    self.play(FadeIn(tail_note, shift=DOWN * 0.08), run_time=rt(0.45))
    pause(3.6)
    self.play(FadeOut(formula_stack), Write(random_test), run_time=rt(0.65))
    pause(2.8)
    conclusion = self.idea_caption("Probability makes the decision", color=YELLOW)
    final_rule = VGroup(
        Text("random-like agreement means different irises", font=FONT_BODY, font_size=22, color=RED, disable_ligatures=True),
        Text("too much agreement means likely same iris", font=FONT_BODY, font_size=22, color=GREEN, disable_ligatures=True),
    ).arrange(DOWN, buff=0.16).move_to(UP * 2.05)
    for line in final_rule:
        self.fit_to_box(line, 6.8, 0.28)
    self.play(FadeOut(random_test), FadeOut(tail_note), FadeIn(final_rule, shift=UP * 0.08), Write(conclusion), run_time=rt(0.65))
    pause(2.6)
    self.hold_section()
    self.clear_scene()


class IrisPart6Probability(IrisBaseScene):
    """8:40-9:40 - Probability payoff."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s06_probability")
        self.render_section(lambda: play_part_7(self), self.section_duration("s06_probability", 60))
