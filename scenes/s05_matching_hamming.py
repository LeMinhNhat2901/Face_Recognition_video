from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from manim import *

from config import BLUE, CYAN, FONT_BODY, FONT_TITLE, GREEN, MUTED, RED, TEXT, YELLOW
from scenes.common.iris_base import IrisBaseScene
from utils.animation_helpers import make_bit_row


def circular_shift(bits, shift: int):
    n = len(bits)
    return [bits[(i - shift) % n] for i in range(n)]


def matching_state(code_a, raw_probe, valid, shift: int):
    code_b = circular_shift(raw_probe, shift)
    xor_bits = [a ^ b for a, b in zip(code_a, code_b)]
    valid_xor = [x & v for x, v in zip(xor_bits, valid)]
    valid_count = sum(valid)
    disagreements = sum(valid_xor)
    hd = disagreements / valid_count if valid_count else 1
    return code_b, xor_bits, valid_xor, disagreements, valid_count, hd


def tint_bit_row(row, bits, one_color=BLUE, zero_color="#172235"):
    for idx, bit in enumerate(bits):
        row[1][idx][0].set_fill(one_color if bit else zero_color, opacity=0.92)
        row[1][idx][1].set_color(WHITE)
    return row


def style_mask_row(row, mask):
    for idx, value in enumerate(mask):
        if value == 0:
            row[1][idx][0].set_fill(GRAY_D, opacity=0.85)
            row[1][idx][1].set_color(GRAY_B)
        else:
            row[1][idx][0].set_fill("#223149", opacity=1)
    return row


def style_xor_row(row, xor_bits, valid=None):
    for idx, bit in enumerate(xor_bits):
        if valid is not None and valid[idx] == 0:
            row[1][idx][0].set_fill(GRAY_D, opacity=0.82)
            row[1][idx][1].set_color(GRAY_B)
        else:
            row[1][idx][0].set_fill(RED if bit else GREEN, opacity=0.88)
            row[1][idx][1].set_color(WHITE)
    return row


def shift_search_plot(shifts, hds, best_shift):
    frame = RoundedRectangle(width=5.3, height=1.55, corner_radius=0.1, color=WHITE, stroke_opacity=0.28)
    title = Text("search over circular shifts", font=FONT_BODY, font_size=18, color=TEXT, disable_ligatures=True)
    title.next_to(frame, UP, buff=0.1)
    axis = Line(LEFT * 2.18, RIGHT * 2.18, color=MUTED, stroke_width=2).move_to(frame.get_center() + DOWN * 0.48)
    bars = VGroup()
    labels = VGroup()
    for i, (shift, hd) in enumerate(zip(shifts, hds)):
        height = 0.18 + hd * 0.95
        color = YELLOW if shift == best_shift else CYAN
        bar = Rectangle(width=0.25, height=height, color=color, fill_color=color, fill_opacity=0.75, stroke_width=0)
        bar.align_to(axis, DOWN).shift(UP * height / 2 + LEFT * 1.9 + RIGHT * i * 0.47)
        bars.add(bar)
        labels.add(Text(str(shift), font=FONT_BODY, font_size=13, color=MUTED, disable_ligatures=True).next_to(bar, DOWN, buff=0.08))
    best_idx = shifts.index(best_shift)
    best_dot = Dot(bars[best_idx].get_top(), radius=0.055, color=YELLOW)
    best_label = Text("best", font=FONT_BODY, font_size=16, color=YELLOW, disable_ligatures=True).next_to(best_dot, UP, buff=0.08)
    return VGroup(frame, title, axis, bars, labels, best_dot, best_label)


def play_part_6(self):
    target = getattr(self, "_section_target_seconds", 90) or 90
    pace = max(0.72, target / 60)

    def rt(seconds: float) -> float:
        return seconds * pace

    def pause(seconds: float):
        self.wait(seconds * pace)

    def pull_label_left(row, amount=0.55):
        row[0].shift(LEFT * amount)
        return row

    label = self.section_label("STEP 4: XOR + HAMMING DISTANCE", active_stage=3)

    iris_a = self.optional_image("iris_a", width=2.6)
    iris_b = self.optional_image("iris_b", width=2.6)
    if iris_a is not None and iris_b is not None:
        iris_a.move_to(LEFT * 2.1 + UP * 2.45)
        iris_b.move_to(RIGHT * 2.1 + UP * 2.45)
        image_labels = VGroup(
            Text("Probe iris", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).next_to(iris_a, DOWN, buff=0.12),
            Text("Database iris", font=FONT_BODY, font_size=20, color=TEXT, disable_ligatures=True).next_to(iris_b, DOWN, buff=0.12),
        )
        self.play(FadeIn(iris_a), FadeIn(iris_b), FadeIn(image_labels), run_time=rt(0.75))
        pause(2.0)
        self.play(
            Group(iris_a, image_labels[0]).animate.scale(0.55).to_corner(UL, buff=0.75),
            Group(iris_b, image_labels[1]).animate.scale(0.55).to_corner(UR, buff=0.75),
            run_time=rt(0.65),
        )

    code_a = [1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0]
    raw_probe = circular_shift(code_a, 2)
    for idx in [3, 11, 20]:
        raw_probe[idx] = 1 - raw_probe[idx]
    mask_a = [1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1]
    mask_b = [1, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 1]
    valid = [a & b for a, b in zip(mask_a, mask_b)]

    shifts = list(range(-4, 5))
    states = [matching_state(code_a, raw_probe, valid, shift) for shift in shifts]
    hds = [state[-1] for state in states]
    best_shift = shifts[hds.index(min(hds))]
    best_code, xor_bits, valid_xor, disagreements, valid_count, best_hd = matching_state(code_a, raw_probe, valid, best_shift)
    _, initial_xor, _, initial_disagreements, _, initial_hd = matching_state(code_a, raw_probe, valid, 0)

    title = Text("The code may be rotated", font=FONT_TITLE, font_size=32, color=TEXT, weight=BOLD, disable_ligatures=True)
    title.to_edge(UP, buff=0.78)
    base_row = pull_label_left(tint_bit_row(make_bit_row(code_a, "Database code", 1.35), code_a, one_color=BLUE), 0.62)
    probe_row = pull_label_left(tint_bit_row(make_bit_row(raw_probe, "Probe code", 0.75), raw_probe, one_color=CYAN), 0.56)
    initial_row = pull_label_left(style_xor_row(make_bit_row(initial_xor, "XOR @ shift 0", 0.05), initial_xor, valid), 0.7)
    initial_score = MathTex(
        rf"HD_0=\frac{{{initial_disagreements}}}{{{valid_count}}}={initial_hd:.2f}",
        font_size=34,
        color=RED,
    ).to_edge(DOWN, buff=0.65)
    self.play(FadeIn(title), FadeIn(base_row, shift=UP * 0.2), FadeIn(probe_row, shift=UP * 0.2), run_time=rt(0.85))
    pause(5.0)
    self.play(FadeIn(initial_row), Write(initial_score), run_time=rt(0.75))
    pause(5.0)

    plot = shift_search_plot(shifts, hds, best_shift).move_to(DOWN * 1.45)
    best_probe_row = pull_label_left(tint_bit_row(make_bit_row(best_code, "Probe shifted", 0.75), best_code, one_color=CYAN), 0.7)
    best_score = MathTex(
        rf"HD_{{{best_shift}}}=\frac{{{disagreements}}}{{{valid_count}}}={best_hd:.2f}",
        font_size=34,
        color=YELLOW,
    ).to_edge(DOWN, buff=0.28)
    self.play(FadeOut(initial_row), FadeOut(initial_score), FadeIn(plot), run_time=rt(0.7))
    self.play(Transform(probe_row, best_probe_row), Write(best_score), run_time=rt(0.85))
    self.add_optional_sound("click", gain=-16)
    pause(8.0)

    trusted_title = Text("Compare only trusted bits", font=FONT_TITLE, font_size=32, color=TEXT, weight=BOLD, disable_ligatures=True)
    trusted_title.to_edge(UP, buff=0.78)
    final_base = tint_bit_row(make_bit_row(code_a, "Code A", 1.95), code_a, one_color=BLUE)
    final_probe = tint_bit_row(make_bit_row(best_code, "Code B", 1.35), best_code, one_color=CYAN)
    mask_row_a = style_mask_row(make_bit_row(mask_a, "Mask A", 0.45), mask_a)
    mask_row_b = style_mask_row(make_bit_row(mask_b, "Mask B", -0.15), mask_b)
    rows = VGroup(final_base, final_probe, mask_row_a, mask_row_b)
    self.play(
        Transform(title, trusted_title),
        FadeOut(plot),
        FadeOut(best_score),
        Transform(base_row, final_base),
        Transform(probe_row, final_probe),
        run_time=rt(0.65),
    )
    self.play(FadeIn(mask_row_a), FadeIn(mask_row_b), run_time=rt(0.65))
    pause(5.2)

    xor_row = style_xor_row(make_bit_row(xor_bits, "XOR", -1.15), xor_bits)
    self.play(FadeIn(xor_row), run_time=rt(0.7))
    xor_rule_box = self.soft_box(3.85, 0.72, color=YELLOW, fill_opacity=0.055, stroke_opacity=0.7)
    xor_rule = VGroup(
        MathTex(r"0\oplus0=0,\quad 1\oplus1=0", font_size=25, color=GREEN),
        MathTex(r"0\oplus1=1,\quad 1\oplus0=1", font_size=25, color=RED),
    ).arrange(DOWN, buff=0.1)
    xor_rule.move_to(xor_rule_box)
    xor_rule_group = VGroup(xor_rule_box, xor_rule).to_edge(RIGHT, buff=0.55).shift(DOWN * 0.15)
    self.play(FadeIn(xor_rule_group, shift=LEFT * 0.08), run_time=rt(0.45))
    pause(3.6)

    valid_row = style_xor_row(make_bit_row(valid_xor, "valid XOR", -1.75), valid_xor, valid)
    valid_row[0].shift(LEFT * 0.24)
    formula_full = MathTex(
        r"HD=\frac{\left\|(code_A\oplus code_B)\wedge mask_A\wedge mask_B\right\|}"
        r"{\left\|mask_A\wedge mask_B\right\|}",
        font_size=30,
        color=YELLOW,
    )
    formula_count = MathTex(
        rf"=\frac{{{disagreements}}}{{{valid_count}}}={best_hd:.2f}",
        font_size=36,
        color=TEXT,
    )
    threshold = MathTex(r"0.17<0.32\;\Rightarrow\;\mathrm{MATCH}", font_size=34, color=GREEN)
    formula = VGroup(formula_full, formula_count, threshold).arrange(DOWN, buff=0.08).to_edge(DOWN, buff=0.14)
    self.play(FadeOut(xor_rule_group), FadeIn(valid_row), Write(formula), run_time=rt(0.85))
    pause(8.0)

    same_curve = shift_search_plot(shifts, hds, best_shift).scale(0.78)
    same_curve[1].become(Text("same eye: one shift wins", font=FONT_BODY, font_size=18, color=GREEN, disable_ligatures=True).next_to(same_curve[0], UP, buff=0.08))
    different_hds = [0.52, 0.47, 0.55, 0.50, 0.58, 0.49, 0.53, 0.51, 0.56]
    different_curve = shift_search_plot(shifts, different_hds, 1).scale(0.78)
    different_curve[1].become(Text("different eye: no shift saves it", font=FONT_BODY, font_size=18, color=RED, disable_ligatures=True).next_to(different_curve[0], UP, buff=0.08))
    comparison = VGroup(same_curve, different_curve).arrange(RIGHT, buff=0.55).move_to(DOWN * 0.35)
    bridge = self.idea_caption("Low score is meaningful only after alignment and masking", color=YELLOW)
    self.play(
        FadeOut(rows),
        FadeOut(base_row),
        FadeOut(probe_row),
        FadeOut(xor_row),
        FadeOut(valid_row),
        FadeOut(formula),
        FadeIn(comparison),
        run_time=rt(0.75),
    )
    self.play(Write(bridge), run_time=rt(0.55))
    pause(5.0)
    self.hold_section()
    self.clear_scene()


class IrisPart5MatchingHamming(IrisBaseScene):
    """7:10-8:40 - XOR, masks, and Hamming Distance."""

    def construct(self):
        self.prepare_scene()
        self.add_section_voiceover("s05_matching_hamming")
        self.render_section(lambda: play_part_6(self), self.section_duration("s05_matching_hamming", 90))
